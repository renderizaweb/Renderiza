"""Gera a música da abertura com o ACE-Step 1.5 (licença MIT, treinado com músicas licenciadas).

Música inteira de uma vez: voz cantando a letra em português e instrumentos.
Precisa do código (git clone https://github.com/ace-step/ACE-Step-1.5) e dos pesos
(huggingface: ACE-Step/Ace-Step1.5, na pasta checkpoints/ do código), em Python 3.12.
Roda em CPU (mais lento).
Uso: ACESTEP_DIR=<pasta do código> python gerar_musica.py <pasta de saída> [semente ...]
"""
import os
import sys

ACE = os.environ['ACESTEP_DIR']
sys.path.insert(0, ACE)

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


def main(saida, sementes):
    os.makedirs(saida, exist_ok=True)
    dit = AceStepHandler()
    print(dit.initialize_service(project_root=ACE, config_path="acestep-v15-turbo", device="cpu"))
    lm = LLMHandler()
    print(lm.initialize(checkpoint_dir=os.path.join(ACE, "checkpoints"), lm_model_path="acestep-5Hz-lm-1.7B",
                        backend="pt", device="cpu"))
    for semente in sementes:
        params = GenerationParams(caption=ESTILO, lyrics=LETRA, vocal_language="pt", bpm=110, duration=32,
                                  seed=semente, thinking=True)
        config = GenerationConfig(batch_size=1, audio_format="wav", use_random_seed=False, seeds=[semente])
        r = generate_music(dit, lm, params, config, save_dir=saida)
        if r.success:
            for a in r.audios:
                print("ok:", semente, a['path'])
        else:
            print("erro:", semente, r.error)


if __name__ == '__main__':
    main(sys.argv[1], [int(s) for s in sys.argv[2:]] or [42])
