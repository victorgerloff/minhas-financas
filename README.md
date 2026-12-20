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

## Cartões: compras e pagamentos
Em cada cartão (e parcelado) o app separa:
**saldo inicial + compras (consumo) − pagamentos = saldo atual**, e mostra o limite usado e o disponível.
Use 🛒 **Compra** para registrar o que usou do limite e **Pagamento** para o que pagou.

## Notificações
Ative em **Ajustes → Notificações** em cada aparelho. Avisa X dias antes do vencimento, no dia e no dia
seguinte (se ainda não foi pago), no horário escolhido, e avisa cada compra registrada em outro aparelho.
- **Android (app):** chegam mesmo com o app fechado.
- **Computador (app):** o app fica perto do relógio (bandeja) e abre junto com o computador.
- **Navegador / iPhone:** aparecem enquanto o app estiver aberto. Para o iPhone receber com o app fechado é
  preciso um servidor de envio (Firebase Cloud Functions, plano Blaze) — ainda não configurado.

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
6. Coloque os dois em `docs/config.js` (ou digite na tela de entrada na primeira vez).
7. Abra o app → **Primeira vez? Criar conta** → crie seu login. Use esse mesmo login no celular e no computador.
8. (Opcional, mais seguro) Depois de criar sua conta: Authentication → Configurações → **Ações do usuário** →
   desmarque **Ativar criação de contas**, para ninguém mais criar login no seu projeto.

## Publicar o app (para instalar)
- **GitHub Pages**: Settings → Pages → Branch `main`, pasta `/docs`. O app fica em
  `https://<seu-usuario>.github.io/<repositório>/`. (Em repositório privado, o Pages exige plano pago do GitHub.)
- Ou **Firebase Hosting** no mesmo projeto do Firebase.

Depois, abra o endereço:
- **iPhone (Safari):** Compartilhar → "Adicionar à Tela de Início".
- **Android (Chrome):** menu ⋮ → "Instalar app".
- **Computador (Chrome/Edge):** ícone de instalar na barra de endereço.

## Apps para baixar (Android, Windows, Mac)
Os apps são gerados automaticamente pelo GitHub (aba **Actions → Gerar apps**) e ficam na página
**Releases** do repositório, sempre com o mesmo link para a última versão:

| Aparelho | Arquivo |
|---|---|
| Android | `MinhasFinancas-Android.apk` |
| Windows | `MinhasFinancas-Windows.exe` |
| Mac com chip Apple (M1, M2…) | `MinhasFinancas-Mac.dmg` |
| Mac com processador Intel | `MinhasFinancas-Mac-Intel.dmg` |
| iPhone | sem arquivo: Safari → Compartilhar → "Adicionar à Tela de Início" |

Link direto: `https://github.com/<usuário>/minhas-financas/releases/latest`

**Versões novas são geradas sozinhas** a cada atualização do app no branch `main` (ou em Actions → *Gerar apps* → *Run workflow*).

Por que o iPhone fica de fora: a Apple só deixa instalar apps pela App Store/TestFlight, o que exige a
conta de desenvolvedor paga (US$ 99/ano). Pelo Safari o app abre em tela cheia, com ícone, igual a um app.

Avisos normais na 1ª instalação (os apps não são assinados por uma loja):
- Android: permitir "instalar apps desconhecidos" para o navegador/arquivos.
- Windows: "O Windows protegeu o computador" → *Mais informações* → *Executar assim mesmo*.
- Mac: clique com o botão direito no app → *Abrir* (ou Ajustes do Sistema → Privacidade e Segurança → *Abrir mesmo assim*).

**Assinatura do Android:** o APK é assinado com uma chave guardada nos segredos do repositório
(`ANDROID_KEYSTORE_BASE64`, `ANDROID_KEYSTORE_PASSWORD`, `ANDROID_KEY_ALIAS`, `ANDROID_KEY_PASSWORD`).
Sem esses segredos, o GitHub gera um APK de teste que não atualiza por cima do anterior.

## Arquivos
- `docs/`: o app (HTML, CSS e JavaScript, sem build). É o mesmo código no site, no Android e no computador.
  - `docs/config.js`: endereço do banco, chave Web API do Firebase e link de downloads.
- `android/`: projeto Android (Capacitor) que empacota `docs/` num APK.
- `electron/`: janela do app para Windows e Mac (Electron).
- `.github/workflows/release.yml`: gera os apps e publica em Releases.
- `database.rules.json`: regras de segurança do banco.
- `scripts/icons.py`: gera todos os ícones.
