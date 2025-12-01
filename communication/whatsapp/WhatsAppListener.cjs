// WhatsAppListener.cjs
class WhatsAppListener {
    constructor(agent, service) {
        this.agent = agent;
        this.service = service;

        this.agent.onMessage(message => {
            this.service.handleMessage(message);
        });
    }
}

module.exports = WhatsAppListener;
