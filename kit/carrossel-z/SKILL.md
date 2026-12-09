---
name: carrossel-z
description: Escreve, valida e renderiza carrosséis editoriais 4:5 a partir de um tema, de fatos ou de um roteiro existente. Use para pedidos de carrossel com tese, caso ou explicação que precisam de roteiro JSON, slides PNG e legenda.
---

# Carrossel Z

1. Leia [PROMPT.md](PROMPT.md) e use as entradas do pedido. Escolha o arco pelo material disponível e defina o que resolve a pergunta da capa.
2. Escreva o roteiro em uma pasta da entrega, com caminhos de imagem relativos a ele. Se usar imagem gerada no Codex, use ImageGen e salve o arquivo antes de apontar para ele. Para registros fictícios, use o painel `evidencia` com indicação de simulação na própria tela.
3. A partir da raiz do projeto, rode `python3 motor/carrossel.py <roteiro.json> --validar` e depois `python3 motor/carrossel.py <roteiro.json> --out <pasta-de-saida>`. A raiz está dois níveis acima da pasta real desta skill, seguindo o link de instalação. O renderer requer Python 3.8+ e Chromium.
4. Confira visualmente os PNGs em tamanho de leitura no celular, com atenção a texto cortado, enquadramento e clareza das provas. Corrija o roteiro e refaça o renderer quando necessário. Entregue roteiro, slides PNG e legenda. Publique somente no destino solicitado.
