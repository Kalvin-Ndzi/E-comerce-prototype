```mermaid
erDiagram
    USER {
        int id PK
        string name
        string email
        string role
        datetime created_at
    }
    PRODUCT {
        int id PK
        string name
        string description
        float price
        bool available
        string[] images
        datetime created_at
        datetime updated_at
    }
    CART {
        int id PK
        int user_id FK
        string status
        datetime created_at
    }
    CART_ITEM {
        int id PK
        int cart_id FK
        int product_id FK
        int quantity
    }
    ORDER {
        int id PK
        int user_id FK
        float total_amount
        string status
        datetime created_at
    }
    ORDER_ITEM {
        int id PK
        int order_id FK
        int product_id FK
        string product_name
        float product_price
        int quantity
    }

    USER ||--o{ CART : owns
    USER ||--o{ ORDER : places
    CART ||--|{ CART_ITEM : contains
    PRODUCT ||--o{ CART_ITEM : included_in
    ORDER ||--|{ ORDER_ITEM : contains
    PRODUCT ||--o{ ORDER_ITEM : sold_in
```
