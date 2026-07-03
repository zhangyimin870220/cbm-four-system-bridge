# D2 Syntax Examples

Quick reference for common D2 syntax patterns.

## Basic Syntax

### Simple Diagram

```d2
# Basic connection
node1 -> node2: "label"
```

### With Labels

```d2
title: My Diagram {
  frontend: "Frontend App"
  backend: "Backend API"
  database: "Database"
  
  frontend -> backend: "HTTP"
  backend -> database: "SQL"
}
```

## Shapes

### Common Shapes

```d2
# Rectangle (default)
rect: {
  label: "Rectangle"
  shape: rectangle
}

# Square
sq: {
  label: "Square"
  shape: square
}

# Circle
circ: {
  label: "Circle"
  shape: circle
}

# Cylinder (database)
db: {
  label: "Database"
  shape: cylinder
}

# Cloud
cloud: {
  label: "Cloud Service"
  shape: cloud
}
```

### Shape Reference

| Shape | Use Case |
|-------|-----------|
| `rectangle` (default) | General purpose |
| `square` | Icons, compact nodes |
| `circle` | Start/end points, decisions |
| `cylinder` | Databases, storage |
| `cloud` | Cloud services |
| `text` | Labels, annotations |
| `code` | Code snippets |
| `sql` | Database queries |
| `image` | Embedded images |

## Containers & Nesting

### Basic Container

```d2
container: {
  label: "Container"
  child1 -> child2
}
```

### Multiple Levels

```d2
level1: {
  label: "Level 1"
  
  level2: {
    label: "Level 2"
    
    level3: {
      label: "Level 3"
      a -> b
    }
  }
}
```

### Real-world Example

```d2
microservice: {
  label: "Microservice Architecture"
  
  gateway: "API Gateway"
  
  services: {
    auth: "Auth Service"
    payment: "Payment Service"
    notification: "Notification Service"
  }
  
  database: {
    shape: cylinder
    label: "Shared Database"
  }
  
  gateway -> services.auth
  gateway -> services.payment
  gateway -> services.notification
  services.* -> database
}
```

## Connections

### Basic Connections

```d2
# Arrow (directed)
a -> b: "label"

# Line (undirected)
a -- b: "connection"

# Bidirectional
a <-> b: "sync"
```

### Multiple Connections

```d2
# Same source, different targets
api -> auth: "verify"
api -> db: "query"
api -> cache: "get"

# Multiple labels
api -> db: "SELECT"
api -> db: "INSERT"
api -> db: "UPDATE"
```

### Connection Styles

```d2
# Dashed line
a -.-> b: "dashed"

# Thick line
a ==> b: "important"

# Dotted line
a -..-> b: "dotted"
```

## Styling

### Node Styles

```d2
styled: {
  label: "Styled Node"
  style: {
    fill: "#4ecdc4"
    stroke: "#44a08d"
    stroke-width: 2
    font-size: 14
    font-color: "white"
    bold: true
    italic: false
  }
}
```

### Connection Styles

```d2
a -> b: "styled" {
  style: {
    stroke: "#ff6b6b"
    stroke-width: 3
    animated: true
    dashed: true
  }
}
```

### Container Styles

```d2
container: {
  label: "Styled Container"
  style: {
    fill: "#f7dc6f"
    stroke: "#f4d03f"
    stroke-dash: 5
  }
  
  child1 -> child2
}
```

## Layout Control

### Direction

```d2
# Horizontal (default)
direction: right

# Vertical
direction: down
```

### Spacing

```d2
title: Spacing Example {
  style: {
    gap-size: 50
  }
  
  a -> b
  b -> c
}
```

### Manual Positioning

```d2
node1: {
  label: "Positioned"
  x: 0
  y: 0
}

node2: {
  label: "Also Positioned"
  x: 200
  y: 100
}

node1 -> node2
```

## Advanced Features

### Variables

```d2
# Define variables
color1: "#ff6b6b"
color2: "#4ecdc4"

node1: {
  style.fill: `$color1
}

node2: {
  style.fill: `$color2
}

node1 -> node2
```

### Imports

```d2
# Import from another file
import: "common.d2"

# Use imported elements
common_element -> local_element
```

### Markdown in Labels

```d2
node: {
  label: "**Bold** and *italic* supported"
}
```

## Complete Examples

### Architecture Diagram

```d2
title: Web Application Architecture {
  direction: right
  
  client: {
    label: "Client Browser"
    shape: rectangle
  }
  
  server: {
    label: "Server"
    
    frontend: "Frontend"
    backend: "Backend"
    api: "API Gateway"
    
    frontend -> api
    api -> backend
  }
  
  database: {
    shape: cylinder
    label: "Database"
  }
  
  client -> server.frontend: "HTTPS"
  server.backend -> database: "SQL"
}
```

### Data Flow Diagram

```d2
title: Data Processing Pipeline {
  direction: right
  
  source: "Data Source"
  
  processing: {
    label: "Processing"
    
    extract: "Extract"
    transform: "Transform"
    load: "Load"
    
    extract -> transform -> load
  }
  
  destination: "Data Warehouse"
  
  source -> processing.extract
  processing.load -> destination
}
```

### Network Diagram

```d2
title: Network Topology {
  internet: "Internet" {
    shape: cloud
  }
  
  firewall: "Firewall"
  
  dmz: {
    label: "DMZ"
    web1: "Web Server 1"
    web2: "Web Server 2"
  }
  
  internal: {
    label: "Internal Network"
    app: "App Server"
    db: {
      shape: cylinder
      label: "Database"
    }
  }
  
  internet -> firewall
  firewall -> dmz.web1
  firewall -> dmz.web2
  dmz.* -> internal.app
  internal.app -> internal.db
}
```

## Comparison with Mermaid

### Same Diagram in Both

**D2 (42 tokens):**
```d2
title: API {
  client -> api: "request"
  api -> db: "query"
  db -> api: "result"
  api -> client: "response"
}
```

**Mermaid (68 tokens):**
```mermaid
graph TD
    A[Client] -->|request| B[API]
    B -->|query| C[(Database)]
    C -->|result| B
    B -->|response| A
```

**Token savings: ~38%**
