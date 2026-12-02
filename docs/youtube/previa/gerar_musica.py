"""Gera a música da abertura com o ACE-Step 1.5 (licença MIT, treinado com músicas licenciadas).

Música inteira de uma vez: voz cantando a letra em português e instrumentos.
Precisa do código (git clone https://github.com/ace-step/ACE-Step-1.5) e dos pesos
(huggingface: ACE-Step/Ace-Step1.5, na pasta checkpoints/ do código), em Python 3.12.
Roda em CPU (mais lento).
Uso: ACESTEP_DIR=<pasta do código> python gerar_musica.py <pasta de saída> [semente ...]
"""
import ctypes
import dataclasses
import gc
import json
import os
import sys

import soundfile as sf
import torch

ACE = os.environ['ACESTEP_DIR']
sys.path.insert(0, ACE)

# Ajuste local (na nossa cópia do ACE-Step): na CPU ele carrega em float32 e converte, o que deixa duas cópias
# do modelo na memória e passa de 14 GB. Aqui a CPU usa bfloat16 desde o início, como o ACE-Step já faz em
# GPU Intel (XPU). Idempotente.
_ORQ = os.path.join(ACE, "acestep/core/generation/handler/init_service_orchestrator.py")
_src = open(_ORQ).read()
_old = 'self.dtype = torch.bfloat16 if resolved_device == "xpu" else torch.float32'
if _old in _src:
    open(_ORQ, "w").write(_src.replace(_old, 'self.dtype = torch.bfloat16 if resolved_device in ("xpu", "cpu") else torch.float32'))

from acestep.handler import AceStepHandler  # noqa: E402
from acestep.inference import GenerationConfig, GenerationParams, generate_music  # noqa: E402
from acestep.llm_inference import LLMHandler  # noqa: E402

ESTILO = ("Cheerful Brazilian children's song, nursery rhyme for toddlers, sweet cute young female vocal, "
          "warm and playful, clear modern pop production, ukulele, xylophone, glockenspiel, soft hand claps, "
          "light percussion, bright major key, bouncy and happy")

LETRA = """[verse]
Lá no pasto o sol nasceu
Toda a turma já acordou
Vem dançar, vem pular
Vem com a gente cantar!

[chorus]
A vaquinha faz muuu!
O porquinho faz óinc!
A patinha faz quá quá!
A ovelhinha faz béé!
É a Turma do Pasto!
"""


def _dict(x):
    if dataclasses.is_dataclass(x):
        return {k: _dict(v) for k, v in dataclasses.asdict(x).items()}
    if isinstance(x, (list, tuple)):
        return [_dict(v) for v in x]
    if isinstance(x, dict):
        return {k: _dict(v) for k, v in x.items()}
    if hasattr(x, 'tolist'):
        return x.tolist()
    return x


def tempos(dit, extra, wav, semente):
    """Tempo de cada frase e de cada palavra cantada (alinhamento do próprio modelo), num .json ao lado do .wav."""
    dur = sf.info(wav).duration
    t = dit.get_lyric_timestamp(
        pred_latent=extra["pred_latents"][:1], encoder_hidden_states=extra["encoder_hidden_states"][:1],
        encoder_attention_mask=extra["encoder_attention_mask"][:1], context_latents=extra["context_latents"][:1],
        lyric_token_ids=extra["lyric_token_idss"][:1], total_duration_seconds=float(dur), vocal_language="pt",
        inference_steps=8, seed=semente)
    saida = os.path.splitext(wav)[0] + ".tempos.json"
    json.dump({"duracao": dur, **_dict(t)}, open(saida, "w"), ensure_ascii=False, indent=1)
    print("tempos:", saida, "|", (t.get("lrc_text") or "")[:400].replace("\n", " / "))


def main(saida, sementes):
    os.makedirs(saida, exist_ok=True)
    dit = AceStepHandler()
    print(dit.initialize_service(project_root=ACE, config_path="acestep-v15-turbo", device="cpu"))
    print("DiT em", dit.dtype)
    gc.collect()
    ctypes.CDLL("libc.so.6").malloc_trim(0)
    lm = LLMHandler()
    print(lm.initialize(checkpoint_dir=os.path.join(ACE, "checkpoints"), lm_model_path="acestep-5Hz-lm-1.7B",
                        backend="pt", device="cpu", dtype=torch.bfloat16))
    for semente in sementes:
        params = GenerationParams(caption=ESTILO, lyrics=LETRA, vocal_language="pt", bpm=110, duration=32,
                                  seed=semente, thinking=True)
        config = GenerationConfig(batch_size=1, audio_format="wav", use_random_seed=False, seeds=[semente])
        r = generate_music(dit, lm, params, config, save_dir=saida)
        if r.success:
            for a in r.audios:
                print("ok:", semente, a['path'])
                try:
                    tempos(dit, r.extra_outputs, a['path'], semente)
                except Exception as e:  # o áudio já está salvo; os tempos saem por outro caminho
                    print("sem tempos:", semente, repr(e)[:300])
        else:
            print("erro:", semente, r.error)


if __name__ == '__main__':
    main(sys.argv[1], [int(s) for s in sys.argv[2:]] or [42])
