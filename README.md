# CoffeeApp

A full-stack storefront application for a coffee shop selling whole bean coffee with various roast types and regional options.

## Project Structure

```
CoffeeApp/
├── backend/          # Java Spring Boot backend application
│   ├── pom.xml       # Maven project configuration
│   └── src/
│       └── main/
│           ├── java/com/coffeeapp/
│           │   └── Application.java    # Spring Boot entrypoint
│           └── resources/
│               └── application.properties
├── frontend/         # Static frontend files
│   ├── index.html    # Main HTML page
│   ├── style.css     # Stylesheet
│   └── script.js     # JavaScript functionality
└── README.md         # This file
```

## Backend

The backend is a Java Spring Boot application that serves as the API layer for the coffee shop storefront.

### Prerequisites

- Java 17 or higher
- Maven 3.6 or higher

### Running the Backend

```bash
cd backend
mvn spring-boot:run
```

The server will start on `http://localhost:8080`.

### Building the Backend

```bash
cd backend
mvn clean package
```

## Frontend

The frontend is a simple static web application with HTML, CSS, and JavaScript.

### Files

- **index.html**: Main page with navigation and product sections
- **style.css**: Styling for the storefront
- **script.js**: JavaScript for dynamic content loading

### Running the Frontend

Open `frontend/index.html` in a web browser, or serve it with any static file server:

```bash
cd frontend
# Using Python
python -m http.server 3000

# Or using Node.js (if installed)
npx serve -p 3000
```

The frontend will be available at `http://localhost:3000`.

## Development

- Backend runs on port 8080
- Frontend can be served on any port (default examples use 3000)
- Update `script.js` to connect frontend to backend API endpoints
