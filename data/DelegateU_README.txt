--- Overview ------------------------------------------------------------------------

This Project is a full-stack web application implementing a real-time client-server
architecture using REST APIs, WebSockets, and MongoDB. This system allows multiple
users to interact with shared data while maintaing syncchronized state through event-
driven backend communication.

This project focuses on backend design, real-time data synchronization, and dynamic
frontend rendering.

|    Note: HTTPS, WSS, and database integrations are currently disabled 
|    for testing purposes.


--- System Architecture -------------------------------------------------------------

Frontend
- Communicates with backend REST API to retrieve and update data stored in a 
  MongoDB
- Dynamically generates and updates UI elements based on server responses
- Responds to WebSocket events to reflect real-time updates from other users

Backend
- Implements modular API manager supporting CRUD operations (Create, Read, 
  Update, Delete)
- Handles database interaction with MongoDB
- Uses WEbSocket-based messaging to broadcast state changes to connected clients
- Ensures all users within a shared login/session receive live updates


--- Real-Time Communication ---------------------------------------------------------

This application uses WebSockets to support event-driven communication between 
server and clients:
- Broadcasts updates instantly across active user sessions
- Maintains synchronized application state
- Enables collaborative or multi-user workflows


--- Integrations --------------------------------------------------------------------

- Twilio integration was explored but not completed due toaccount limitations
  requiring business verification


--- Key Technical Concepts ----------------------------------------------------------

- Client-server architecture
- RESTful API design
- Real-time WebSocket communication
- Event-driven backend systems
- Dynamic DOM manipulation
- CRUD data workflows

