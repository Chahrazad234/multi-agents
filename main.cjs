// main.cjs
const WhatsAppAgent = require('./communication/whatsapp/WhatsAppAgent.cjs');
const WhatsAppService = require('./communication/whatsapp/WhatsAppService.cjs');
const WhatsAppListener = require('./communication/whatsapp/WhatsAppListener.cjs');






const agent = new WhatsAppAgent();
const service = new WhatsAppService();
service.attachAgent(agent);
const listener = new WhatsAppListener(agent, service);
