const WhatsAppAgent = require('./WhatsAppAgent.cjs');
const fetch = require('node-fetch'); // fetch fonctionne maintenant

console.log("Initialisation du client WhatsApp...");
const agent = new WhatsAppAgent();

console.log("🟢 WhatsApp System initialisé. Scanne le QR code avec ton téléphone.");

agent.onMessage(async (msg) => {
    console.log(`📩 Message reçu de ${msg.from}: ${msg.body}`);

    try {
        const response = await fetch('http://127.0.0.1:5000/customer', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ message: msg.body })
        });

        const data = await response.json();
        console.log(`💬 Réponse du Customer Agent: ${data.response}`);

        // Envoyer la réponse sur WhatsApp
        await agent.sendMessage(msg.from, data.response);
    } catch (err) {
        console.error('❌ Erreur lors de l’envoi au Customer Agent:', err);
    }
});
