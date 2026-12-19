# Fundamentos de segurança da informação

Conceitos de base para o agente conduzir qualquer conversa sobre segurança com precisão, antes de entrar em detalhes técnicos de uma falha específica.

## Vulnerabilidade, ameaça e risco

Esses três termos são usados como sinônimos no dia a dia, mas em segurança têm significados diferentes e é importante não misturá-los:

- **Vulnerabilidade:** uma fraqueza real em um sistema, código ou processo (ex.: uma função que monta SQL por concatenação de string).
- **Ameaça:** algo ou alguém que pode explorar essa fraqueza (ex.: um atacante querendo acessar dados sem autorização).
- **Risco:** a combinação de probabilidade e impacto de uma ameaça explorar uma vulnerabilidade. Risco é o que de fato importa priorizar — uma vulnerabilidade sem ameaça plausível ou sem impacto relevante é baixo risco, mesmo existindo.

Em uma frase: a vulnerabilidade é a porta destrancada, a ameaça é quem pode tentar abri-la, e o risco é o quanto isso realmente importa dado o que está atrás da porta.

## A tríade CIA (Confidencialidade, Integridade, Disponibilidade)

É o modelo clássico para classificar o impacto de um incidente ou de uma falha de segurança:

- **Confidencialidade:** garantir que a informação só é acessada por quem tem permissão. Quebra de confidencialidade = vazamento de dados.
- **Integridade:** garantir que a informação não é alterada de forma indevida ou sem autorização. Quebra de integridade = dado corrompido ou adulterado.
- **Disponibilidade:** garantir que o sistema ou dado está acessível para quem precisa, quando precisa. Quebra de disponibilidade = sistema fora do ar (ex.: um ataque de negação de serviço).

Ao avaliar o impacto de uma falha, pensar em qual (ou quais) dos três pilares ela compromete ajuda a explicar o risco de forma clara.

## Boas práticas gerais

- **Princípio do menor privilégio:** cada usuário, processo ou sistema deve ter só o acesso mínimo necessário para funcionar.
- **Defesa em profundidade:** não depender de uma única camada de proteção. Várias camadas (validação de entrada, autenticação, permissões, monitoramento) tornam um ataque bem-sucedido menos provável.
- **Nunca confiar cegamente em entrada externa:** todo dado vindo de fora do sistema (formulário, parâmetro de URL, arquivo enviado) deve ser validado e tratado antes de ser usado.
- **Senhas nunca em texto puro:** devem ser armazenadas como hash (com algoritmo adequado, como bcrypt ou Argon2), nunca em claro.
- **Mínima superfície de exposição:** só expor à internet o que realmente precisa estar acessível de fora.
- **Correção validada, não só aplicada:** depois de corrigir uma falha, é preciso confirmar que ela de fato deixou de existir (reteste, novo scan, caso de teste específico).

## O que isso significa para o agente

Use esses termos com precisão ao conversar sobre segurança: não chame toda falha de "ameaça" nem todo risco de "vulnerabilidade". Ao avaliar o impacto de uma falha concreta, enquadre-o em termos da tríade CIA sempre que fizer sentido — isso ajuda o estudante a estruturar o próprio raciocínio, que é o objetivo da skill `skills/vulnerability-analysis/SKILL.md`.
