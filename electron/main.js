// Versão para computador (Windows / Mac): abre o mesmo app de docs/ numa janela própria.
// Ao fechar a janela, o app continua perto do relógio (bandeja) para mandar os lembretes.
const { app, BrowserWindow, shell, Menu, Tray, nativeImage, ipcMain } = require('electron');
const path = require('path');

if (!app.requestSingleInstanceLock()) app.quit();
app.setAppUserModelId('app.minhasfinancas'); // notificações no Windows

const ICON = path.join(__dirname, '..', 'docs', 'icons', 'icon-512.png');
const startHidden = process.argv.includes('--hidden') || app.getLoginItemSettings().wasOpenedAsHidden;
let win, tray, quitting = false;

function createWindow() {
  win = new BrowserWindow({
    width: 1280, height: 840, minWidth: 380, minHeight: 600,
    backgroundColor: '#1c041c', title: 'Minhas Finanças', show: false, icon: ICON,
    webPreferences: { contextIsolation: true, sandbox: true, spellcheck: false, backgroundThrottling: false, preload: path.join(__dirname, 'preload.js') },
  });
  win.loadFile(path.join(__dirname, '..', 'docs', 'index.html'));
  win.once('ready-to-show', () => { if (!startHidden) win.show(); });
  win.on('close', e => { if (!quitting) { e.preventDefault(); win.hide(); } });
  win.webContents.setWindowOpenHandler(({ url }) => { if (/^https?:/.test(url)) shell.openExternal(url); return { action: 'deny' }; });
  win.webContents.on('will-navigate', (e, url) => { if (/^https?:/.test(url)) { e.preventDefault(); shell.openExternal(url); } });
}
function showWindow() { if (!win) createWindow(); win.show(); if (win.isMinimized()) win.restore(); win.focus(); }
function loginItem() { return app.getLoginItemSettings().openAtLogin; }
function setLoginItem(on) { app.setLoginItemSettings({ openAtLogin: on, openAsHidden: true, args: ['--hidden'] }); buildTray(); }
function buildTray() {
  const img = nativeImage.createFromPath(ICON).resize({ width: process.platform === 'darwin' ? 18 : 16 });
  if (!tray) { tray = new Tray(img); tray.setToolTip('Minhas Finanças'); tray.on('click', showWindow); }
  tray.setContextMenu(Menu.buildFromTemplate([
    { label: 'Abrir Minhas Finanças', click: showWindow },
    { label: 'Abrir junto com o computador (para lembrar dos pagamentos)', type: 'checkbox', checked: loginItem(), click: m => setLoginItem(m.checked) },
    { type: 'separator' },
    { label: 'Sair', click: () => { quitting = true; app.quit(); } },
  ]));
}

ipcMain.on('show-window', showWindow);
app.on('second-instance', showWindow);
app.on('before-quit', () => { quitting = true; });
app.whenReady().then(() => {
  if (process.platform !== 'darwin') Menu.setApplicationMenu(null);
  // Na primeira vez, já deixa o app abrir junto com o computador (dá para desligar pelo ícone perto do relógio).
  if (!require('fs').existsSync(path.join(app.getPath('userData'), '.login-set'))) {
    setLoginItem(true);
    require('fs').writeFileSync(path.join(app.getPath('userData'), '.login-set'), '1');
  }
  createWindow(); buildTray();
  app.on('activate', showWindow);
});
app.on('window-all-closed', () => { /* continua na bandeja */ });
