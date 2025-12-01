// whatsapp_to_customer.cjs
const { Client, LocalAuth } = require('whatsapp-web.js');
const qrcode = require('qrcode-terminal');
const fetch = require('node-fetch'); // ou axios si tu préfères

const client = new Client({
    authStrategy: new LocalAuth(), // garde la session pour éviter de rescanner le QR à chaque fois
});

client.on('qr', qr => {
    console.log('📲 Scanner ce QR code avec WhatsApp :');
    qrcode.generate(qr, { small: true });
});

client.on('ready', () => {
    console.log('✅ WhatsApp connecté et prêt !');
});

client.on('message', async msg => {
    console.log(`📩 Message reçu de ${msg.from}: ${msg.body}`);

    try {
        // Envoi du message au Customer Agent via ton endpoint Flask
        const response = await fetch('http://127.0.0.1:5000/customer', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ message: msg.body })
        });

        const data = await response.json();

        // Envoie la réponse de l'agent directement sur WhatsApp
        await client.sendMessage(msg.from, data.response);
        console.log(`✅ Réponse envoyée à ${msg.from}: ${data.response}`);
    } catch (err) {
        console.error('Erreur lors de l\'envoi au Customer Agent :', err);
    }
});

client.initialize();
