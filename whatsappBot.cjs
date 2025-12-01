// whatsappBot.cjs
const qrcode = require('qrcode-terminal');
const { Client } = require('whatsapp-web.js');

// Créer un client WhatsApp
const client = new Client();

client.on('qr', (qr) => {
    // Générer le QR code dans le terminal
    qrcode.generate(qr, { small: true });
    console.log('Scanne ce QR code avec ton téléphone WhatsApp');
});

client.on('ready', () => {
    console.log('Client WhatsApp prêt !');
});

// Lancer le client
client.initialize();
