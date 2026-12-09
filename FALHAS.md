| Data | O que quebrou | Menor correção | Prompt ou infra |
| --- | --- | --- | --- |
| 2026-12-09 | A segunda imagem do topo usava cartões abstratos e não explicava o Carrossel Z | Montar a imagem com três slides da simulação exportada pelo kit: pergunta, agenda vazia e evento registrado | prompt |
| 2026-12-09 | O guia de projeto foi publicado fora do padrão v2 e o Pages usava o modo legado | Validar as três páginas com o verificador INEMA e publicar pelo workflow de Pages | prompt e infra |
| 2026-12-09 | Arquivo de imagem ilegível gerava capa vazia com sucesso | Exigir que o Chromium carregue a imagem antes de aceitar o PNG | infra |
| 2026-12-09 | O motor aceitava roteiro vazio em campos obrigatórios e gerava PNG com painel cortado | Validar campos e rejeitar conteúdo fora do quadro medido no Chromium | infra |
