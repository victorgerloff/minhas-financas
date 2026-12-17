# Minhas Finanças

App pessoal para organizar dívidas, contas fixas, assinaturas e valores a receber.
Funciona no celular e no computador (pode ser instalado como app) e sincroniza em tempo real.

## Como funciona
- **Dívidas** (cartões, parcelados, empréstimos): você informa o **valor total** e cada pagamento
  registrado diminui o "falta pagar" automaticamente. Em **Programar datas** você coloca a data de cada
  pagamento (um só ou uma série: todo mês, a cada 2 semanas ou toda semana).
- **Contas mensais** (casa, carros, Snoopy, pessoal, assinaturas): valor do mês + dia do vencimento.
  O valor do mês diminui conforme você paga e volta cheio no mês seguinte.
- **Dólar e real ficam separados**. Nada é convertido.
- Cada pagamento tem data e pode ter **foto do recibo**.
- **Agenda**: todos os pagamentos com data, mês a mês.

## Configuração (uma vez só, cerca de 5 minutos)
O app guarda os dados num projeto Firebase **só dele** (grátis).

1. Acesse https://console.firebase.google.com → **Criar projeto** (ex.: `minhas-financas`). O Google Analytics pode ficar desligado.
2. **Build → Realtime Database → Criar banco de dados** → escolha a região → **Iniciar no modo bloqueado**.
3. Na aba **Regras** do banco, cole o conteúdo de `database.rules.json` deste repositório e clique em **Publicar**.
   (Cada login só consegue ler e gravar os próprios dados.)
4. **Build → Authentication → Começar → E-mail/senha → Ativar**.
5. Copie:
   - o **endereço do banco**, mostrado no topo do Realtime Database (`https://….firebaseio.com`);
   - a **chave Web API**: ⚙️ Configurações do projeto → Geral → registre um app da Web (`</>`) e copie o `apiKey`.
6. Coloque os dois em `config.js` (ou digite na tela de entrada na primeira vez).
7. Abra o app → **Primeira vez? Criar conta** → crie seu login. Use esse mesmo login no celular e no computador.
8. (Opcional, mais seguro) Depois de criar sua conta: Authentication → Configurações → **Ações do usuário** →
   desmarque **Ativar criação de contas**, para ninguém mais criar login no seu projeto.

## Publicar o app (para instalar)
- **GitHub Pages**: Settings → Pages → Branch `main`, pasta `/ (root)`. O app fica em
  `https://<seu-usuario>.github.io/<repositório>/`. (Em repositório privado, o Pages exige plano pago do GitHub.)
- Ou **Firebase Hosting** no mesmo projeto do Firebase.

Depois, abra o endereço:
- **iPhone (Safari):** Compartilhar → "Adicionar à Tela de Início".
- **Android (Chrome):** menu ⋮ → "Instalar app".
- **Computador (Chrome/Edge):** ícone de instalar na barra de endereço.

## Arquivos
- `index.html`: o app inteiro (HTML, CSS e JavaScript, sem build).
- `config.js`: endereço do banco e chave Web API do Firebase.
- `database.rules.json`: regras de segurança do banco.
- `manifest.json`, `sw.js`, `icons/`: instalação e funcionamento offline.
