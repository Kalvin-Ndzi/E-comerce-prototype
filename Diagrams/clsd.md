```mermaid
classDiagram
class User {
    +int id
    +string name
    +string email
    +string role
    +datetime created_at
    +login()
    +logout()
}

class Product {
    +int id
    +string name
    +string description
    +float price
    +bool available
    +string[] images
    +datetime created_at
    +datetime updated_at
    +updatePrice()
    +toggleAvailability()
}

class Cart {
    +int id
    +User user
    +string status
    +datetime created_at
    +addItem(product, quantity)
    +removeItem(product)
    +updateItemQuantity(product, quantity)
}

class CartItem {
    +int id
    +Cart cart
    +Product product
    +int quantity
}

class Order {
    +int id
    +User user
    +float total_amount
    +string status
    +datetime created_at
    +placeOrder()
}

class OrderItem {
    +int id
    +Order order
    +Product product
    +string product_name
    +float product_price
    +int quantity
}

User "1" --> "0..*" Cart : owns
User "1" --> "0..*" Order : places
Cart "1" --> "0..*" CartItem : contains
Product "1" --> "0..*" CartItem : included_in
Order "1" --> "0..*" OrderItem : contains
Product "1" --> "0..*" OrderItem : sold_in
```
