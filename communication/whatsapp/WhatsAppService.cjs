// WhatsAppService.cjs
const Templates = require('./WhatsAppTemplates.cjs');

class WhatsAppService {
    handleMessage(message) {
        console.log(`Message reçu de ${message.from}: ${message.body}`);

        let reply = Templates.getReply(message.body);
        this.sendMessage(message.from, reply);
    }

    sendMessage(to, message) {
        this.agent.sendMessage(to, message);
    }

    attachAgent(agent) {
        this.agent = agent;
    }
}

module.exports = WhatsAppService;
