// Ponte mínima entre a página e o app de computador: trazer a janela para frente ao clicar numa notificação.
const { contextBridge, ipcRenderer } = require('electron');
contextBridge.exposeInMainWorld('finDesktop', { show: () => ipcRenderer.send('show-window') });
