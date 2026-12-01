const express = require('express');
const fs = require('fs');
const path = require('path');

const app = express();
const PORT = 3000;

app.use(express.json());

const logsDir = path.join(__dirname, 'received-events');
if (!fs.existsSync(logsDir)) {
    fs.mkdirSync(logsDir, { recursive: true });
}

app.post('/events/users', (req, res) => {
    const timestamp = new Date().toISOString();
    const eventData = {
        timestamp,
        type: 'user-event',
        data: req.body
    };

    console.log('Received user event:', JSON.stringify(eventData));

    const logFile = path.join(logsDir, 'user-events.log');
    fs.appendFileSync(logFile, JSON.stringify(eventData) + '\n');

    res.status(200).json({
        message: 'User event received successfully',
        eventId: `user-${Date.now()}`
    });
});

app.post('/events/orders', (req, res) => {
    const timestamp = new Date().toISOString();
    const eventData = {
        timestamp,
        type: 'order-event',
        data: req.body
    };

    console.log('Received order event:', JSON.stringify(eventData));

    const logFile = path.join(logsDir, 'order-events.log');
    fs.appendFileSync(logFile, JSON.stringify(eventData) + '\n');

    res.status(200).json({
        message: 'Order event received successfully',
        eventId: `order-${Date.now()}`
    });
});

app.get('/health', (req, res) => {
    res.status(200).json({ status: 'healthy', timestamp: new Date().toISOString() });
});

app.listen(PORT, () => {
    console.log(`Event sink service running on port ${PORT}`);
});
