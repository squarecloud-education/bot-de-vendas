<p align="center">
  <a href="https://squarecloud.app/pt-br/bots/discord"><img alt="Bot de vendas para Discord: Para Discord, em Python, com pagamento por Pix" src="https://cdn.squarecloud.app/png/github/cover/bot-de-vendas.png" width="100%"></a>
</p>

# Bot de vendas para Discord em Python, com Pix

> **In English:** a Discord sales bot in Python (discord.py) that takes Pix payments through Mercado Pago and opens a private thread for each order. The README is in Portuguese because the project comes from a YouTube tutorial series in Portuguese.

Bot de vendas feito com [discord.py](https://discordpy.readthedocs.io/en/stable/) e a [API do Mercado Pago](https://www.mercadopago.com.br/developers/pt): você cadastra os produtos pelo Discord, o cliente paga com um QR Code Pix, e o bot confirma o pagamento e abre um atendimento privado. O código foi escrito passo a passo em uma série de vídeos do canal da **Square Cloud** e está pronto para hospedar.

**[Assista à série](https://youtu.be/C8ZBov6lQl0)** · [Hospede o bot](#como-hospedar-na-square-cloud) · [Rode no seu computador](#rodando-no-seu-computador)

<table>
<tr>
<td width="33%" valign="top"><picture><source media="(prefers-color-scheme: dark)" srcset="https://cdn.squarecloud.app/png/github/tile/shop-dark.png"><img alt="Uma vitrine com três produtos" src="https://cdn.squarecloud.app/png/github/tile/shop-light.png" width="100%"></picture><br><b>Vitrine no canal</b><br>Produtos com preço, estoque e botão Comprar.</td>
<td width="33%" valign="top"><picture><source media="(prefers-color-scheme: dark)" srcset="https://cdn.squarecloud.app/png/github/tile/pix-dark.png"><img alt="Um QR Code e a confirmação" src="https://cdn.squarecloud.app/png/github/tile/pix-light.png" width="100%"></picture><br><b>Pagamento por Pix</b><br>QR Code pelo Mercado Pago, só para quem compra.</td>
<td width="33%" valign="top"><picture><source media="(prefers-color-scheme: dark)" srcset="https://cdn.squarecloud.app/png/github/tile/talk-dark.png"><img alt="Dois balões de conversa" src="https://cdn.squarecloud.app/png/github/tile/talk-light.png" width="100%"></picture><br><b>Atendimento privado</b><br>Pagou, abre uma thread com a equipe.</td>
</tr>
</table>

| Do que você precisa | |
| --- | --- |
| Memória | 256 MB de RAM |
| Plano | [Hobby](https://squarecloud.app/pt-br/pricing) ou superior |
| Linguagem | Python 3.11 ou mais recente, com discord.py 2.7 e SQLAlchemy 2.1 |
| Banco de dados | SQLite (`database.db`), dentro da própria aplicação |
| Pagamento | Uma conta do Mercado Pago |

## Funcionalidades

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="https://cdn.squarecloud.app/png/github/band/venda-dark.png"><img alt="O cliente escolhe, paga por Pix e fala com a equipe" src="https://cdn.squarecloud.app/png/github/band/venda-light.png" width="100%"></picture></p>

- `/gerenciar`: cadastra, edita e remove produtos, com preço, descrição, estoque e visibilidade.
- `!mostrar_produtos`: publica a vitrine com um botão **Comprar** em cada produto.
- Cobrança por Pix com QR Code, visível só para quem está comprando.
- Depois do pagamento aprovado, o estoque diminui e o bot cria uma thread privada com o cliente e a equipe.

Só quem tem o cargo definido em `CARGO_GESTOR_ID` pode usar os dois comandos.

## Como hospedar na Square Cloud

### 1. Crie sua conta e escolha um plano

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="https://cdn.squarecloud.app/png/github/band/account-dark.png"><img alt="A sua conta, o plano e o pagamento" src="https://cdn.squarecloud.app/png/github/band/account-light.png" width="100%"></picture></p>

1. Cadastre-se na [página de cadastro da Square Cloud](https://squarecloud.app/pt-br/signup) com o seu e-mail.
2. Escolha um plano. A hospedagem precisa de um plano ativo, e o envio do projeto pede um. Este bot usa só **256 MB de RAM**: o **plano Hobby** é suficiente e ainda sobra espaço para outros bots. Compare todos na [página de planos](https://squarecloud.app/pt-br/pricing).

### 2. Crie o bot no Discord

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="https://cdn.squarecloud.app/png/github/band/bot-dark.png"><img alt="O bot no Discord, o token e o convite" src="https://cdn.squarecloud.app/png/github/band/bot-light.png" width="100%"></picture></p>

1. No [Discord Developer Portal](https://discord.com/developers/applications), clique em **New Application** e dê um nome ao bot.
2. Na aba **Bot**, clique em **Reset Token** e copie o token. Guarde-o em segredo: ele controla o seu bot.
3. Na mesma aba, em **Privileged Gateway Intents**, ative **Presence Intent**, **Server Members Intent** e **Message Content Intent**.
4. Convide o bot para o seu servidor: em **OAuth2 > URL Generator**, marque `bot` e `applications.commands`, dê as permissões **Send Messages**, **Manage Messages**, **Read Message History**, **Create Private Threads** e **Send Messages in Threads** e abra o link gerado.

### 3. Pegue a chave do Mercado Pago

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="https://cdn.squarecloud.app/png/github/band/chave-dark.png"><img alt="A chave do Mercado Pago gera as cobranças Pix" src="https://cdn.squarecloud.app/png/github/band/chave-light.png" width="100%"></picture></p>

No [painel de desenvolvedores do Mercado Pago](https://www.mercadopago.com.br/developers/panel/app), crie uma aplicação e copie o **Access Token** das credenciais de produção. É com ele que o bot gera as cobranças Pix.

### 4. Prepare o projeto

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="https://cdn.squarecloud.app/png/github/band/download-dark.png"><img alt="Do repositório para um arquivo zip" src="https://cdn.squarecloud.app/png/github/band/download-light.png" width="100%"></picture></p>

1. No topo desta página, clique em **Code > Download ZIP** e extraia o arquivo.
2. Abra a pasta extraída, selecione **todos os arquivos dentro dela** e compacte-os em um novo `.zip`. Compacte os arquivos, não a pasta: o `squarecloud.app` precisa ficar na raiz do zip.

### 5. Envie para a Square Cloud

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="https://cdn.squarecloud.app/png/github/band/upload-dark.png"><img alt="O zip sobe e a aplicação fica online" src="https://cdn.squarecloud.app/png/github/band/upload-light.png" width="100%"></picture></p>

1. Abra a [página de nova aplicação](https://squarecloud.app/pt-br/dashboard/new) e solte nela o `.zip` que você criou.
2. Em **Variáveis de ambiente**, adicione:

   | Variável | Valor |
   | --- | --- |
   | `BOT_TOKEN` | O token do bot (passo 2) |
   | `MP_TOKEN` | O Access Token do Mercado Pago (passo 3) |
   | `CARGO_GESTOR_ID` | O ID do cargo que pode gerenciar os produtos |
   | `CANAL_LOJA_ID` | O ID do canal da loja |

3. Clique em **Realizar o deploy**.

> **Como copiar um ID no Discord:** ative o **Modo de desenvolvedor** em **Configurações > Avançado**, clique com o botão direito no cargo, canal ou usuário e escolha **Copiar ID**.

Os produtos ficam em um banco SQLite (`database.db`) dentro da própria aplicação, sem precisar de outro serviço. Para usar outro banco, defina `DATABASE_URI` com a URL de conexão no formato do SQLAlchemy.

### 6. Teste o bot

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="https://cdn.squarecloud.app/png/github/band/test-dark.png"><img alt="O bot responde no Discord e os logs mostram" src="https://cdn.squarecloud.app/png/github/band/test-light.png" width="100%"></picture></p>

Com o cargo de `CARGO_GESTOR_ID`, use `/gerenciar` para cadastrar os produtos e envie `!mostrar_produtos` no canal da loja para publicar a vitrine. Reserve esse canal só para a loja: ao atualizar a vitrine, o bot edita a última mensagem dele.

Se o bot não responder, abra a aplicação no [dashboard da Square Cloud](https://squarecloud.app/pt-br/dashboard) e confira os logs. O [guia de bots do Discord](https://docs.squarecloud.app/pt-br/tutorials/bots/discord) tem mais detalhes, e [esta página](https://docs.squarecloud.app/pt-br/platform/troubleshooting/discord-bot-errors) explica os erros mais comuns.

## Rodando no seu computador

<p align="center"><picture><source media="(prefers-color-scheme: dark)" srcset="https://cdn.squarecloud.app/png/github/band/local-dark.png"><img alt="O terminal, as variáveis e o bot no Discord" src="https://cdn.squarecloud.app/png/github/band/local-light.png" width="100%"></picture></p>

1. Instale as dependências: `pip install -r requirements.txt`
2. Copie o arquivo `.env.example` para `.env` e preencha as variáveis. O `.env` fica fora do Git: nunca publique o seu token.
3. Rode o bot: `python main.py`

## Ajuda e contribuição

- Dúvidas sobre hospedagem: [suporte da Square Cloud](https://squarecloud.app/pt-br/support) ou a [comunidade no Discord](https://discord.gg/squarecloudofc).
- Um problema neste projeto: abra uma issue ou um pull request neste repositório.
- Uma falha de segurança: avise em particular, como explica a [política de divulgação de vulnerabilidades](https://squarecloud.app/pt-br/legal/disclosure).

Mais projetos prontos para hospedar: [Square Cloud Education](https://github.com/squarecloud-education).

<p align="center">
  <a href="https://squarecloud.app/pt-br/signup"><img alt="Square Cloud: hospedagem em nuvem all-in-one. Aplicações, bancos de dados, armazenamento, rede e IA em um só lugar" src="https://cdn.squarecloud.app/png/github/cover/footer-pt.png" width="100%"></a>
</p>
