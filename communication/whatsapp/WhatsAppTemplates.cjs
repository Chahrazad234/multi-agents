// WhatsAppTemplates.cjs
class WhatsAppTemplates {
    static getReply(text) {
        const lower = text.toLowerCase();
        if (lower.includes('salut')) return 'Salut 👋 ! Comment ça va ?';
        if (lower.includes('commande')) return 'Votre commande est en cours de traitement.';
        return 'Merci pour votre message ! Nous reviendrons vers vous bientôt.';
    }
}

module.exports = WhatsAppTemplates;
