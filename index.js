const { Client } = require("whatsapp-web.js");
const qrcode = require("qrcode-terminal");

// Création du client
const client = new Client();

// Afficher le QR Code dans le terminal
client.on("qr", (qr) => {
    qrcode.generate(qr, { small: true });
});

// Quand le client est prêt
client.on("ready", () => {
    console.log("✅ Client WhatsApp prêt !");

    // Mets ton numéro (sans le + au début)
    const number = "212626240508";  
    const chatId = number + "@c.us";

    // Envoi d’un message test
    client.sendMessage(chatId, "Salut 👋 c'est mon premier bot WhatsApp !");
    console.log("📩 Message envoyé !");
});

// Lancer le client
client.initialize();
