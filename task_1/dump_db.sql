CREATE DATABASE IF NOT EXISTS task_1;
       use task_1;

create table users (
    id int primary key auto_increment,
    name varchar(100) not null,
    email varchar(150) not null unique
);

create table orders (
    id int primary key auto_increment,
    user_id int not null,
    order_date DATE not null,
    foreign key (user_id) references users(id)
                    on delete cascade
);

create table products (
    id int primary key auto_increment,
    name varchar(150) not null,
    category varchar(100) not null,
    price decimal(10,2) not null
);

create table order_items (
    id int primary key auto_increment,
    order_id int not null,
    product_id int not null,
    quantity int not null,
    price decimal(10,2),
    foreign key (order_id) references orders(id)
                         on delete cascade,
    foreign key (product_id) references products(id)
                         on delete cascade
);


insert into users (name, email)
values
    ('Ivan Borov', 'plateisfashion@gmail.com'),
    ('Egor Kridov', 'egor@gmail.com'),
    ('Vlad Topalov', 'topalove@mail.ru'),
    ('Roman Gerov', 'romanchello@gmail.com'),
    ('Stepan Remak', 'stepan4ik@ya.ru');

insert into orders (user_id, order_date)
values
    (1, '2025-10-12'),
    (2, '2025-10-14'),
    (3, '2025-10-15'),
    (1, '2025-10-19'),
    (2, '2025-10-19'),
    (2, '2025-10-21'),
    (5, '2025-11-01'),
    (5, '2025-11-12'),
    (5, '2025-11-15'),
    (5, '2025-11-21');

insert into products (name, category, price)
values
    ('iPhone 15', 'Electronics', 1200.00),
    ('MacBook Air', 'Electronics', 1800.00),
    ('Велосипед Giant', 'Sport', 500.12),
    ('Велосипед Commencal', 'Sport', 7988.12),
    ('Nintendo приставка', 'Electronics', 1200.10),
    ('Пылесос LG', 'Electronics', 1996.19),
    ('MacBook Pro', 'Electronics', 4899.22),
    ('Спортианый костюм Nike', 'Clothes', 996.44),
    ('Велотренажер', 'Sport', 2196.99),
    ('Кроссовки Adidas Limited Edition', 'Clothes', 3122.89);

insert into order_items (order_id, product_id, quantity, price)
values
    (1, 1, 1, 1200.00),
    (1, 4, 3, 7988.12),
    (2, 2, 1, 1800.00),
    (2, 10, 1, 3122.89),

    (3, 7, 2, 4899.22),
    (3, 6, 1, 1996.19),
    (3, 9, 1, 2196.99),

    (4, 3, 2, 500.12),

    (5, 8, 1, 996.44);
