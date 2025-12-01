// WhatsAppAgent.cjs
const qrcode = require('qrcode-terminal');
const { Client, LocalAuth } = require('whatsapp-web.js');

class WhatsAppAgent {
    constructor() {
        this.client = new Client({
            authStrategy: new LocalAuth()
        });

        this.client.on('qr', qr => {
            console.log("📲 QR code généré :");
            qrcode.generate(qr, { small: true });
        });

        this.client.on('ready', () => {
            console.log("✅ WhatsApp Agent prêt !");
        });

        this.client.on('message', msg => {
            console.log(`📩 Message reçu de ${msg.from}: ${msg.body}`);
        });

        this.client.initialize();
    }

    onMessage(callback) {
        this.client.on('message', callback);
    }

    sendMessage(to, msg) {
        this.client.sendMessage(to, msg);
    }
}

module.exports = WhatsAppAgent;
