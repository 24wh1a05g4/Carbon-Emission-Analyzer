
// Import required modules
const http = require('http');
const os = require('os');
const path = require('path');
const EventEmitter = require('events');

// Create an event emitter object
const eventEmitter = new EventEmitter();

// Define a custom event
eventEmitter.on('greet', () => {
    console.log("Hello! Event triggered successfully.");
});

// Create server
const server = http.createServer((req, res) => {

    // Trigger event
    eventEmitter.emit('greet');

    // Use OS module
    const systemInfo = {
        platform: os.platform(),
        cpuCores: os.cpus().length,
        freeMemory: os.freemem(),
        totalMemory: os.totalmem()
    };

    // Use Path module
    const filePath = path.join(__dirname, 'files', 'demo.txt');

    // Send response
    res.writeHead(200, { 'Content-Type': 'application/json' });
    res.end(JSON.stringify({
        message: "Custom Node.js Server Running",
        systemInfo: systemInfo,
        filePath: filePath
    }));
});

// Run server
server.listen(3000, () => {
    console.log("Server is running at http://localhost:3000");
});
