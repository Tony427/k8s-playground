-- Initialize sample data for order management system

-- Sample orders
INSERT INTO orders (order_number, customer_name, customer_address, status, order_date, estimated_delivery, subtotal, shipping_fee, tax, discount, total)
VALUES
('123-4567890', 'Jane Doe', '123 Market St, Suite 400
San Francisco, CA 94103
United States', 'shipped', NOW() - INTERVAL '5 days', NOW() + INTERVAL '1 day', 174.99, 5.00, 15.75, 10.00, 185.74),

('234-5678901', '王小明', '台北市信義區信義路五段7號
台灣', 'processing', NOW() - INTERVAL '2 days', NOW() + INTERVAL '5 days', 299.99, 0.00, 15.00, 0.00, 314.99),

('345-6789012', 'John Smith', '456 Oak Avenue
New York, NY 10001
United States', 'delivered', NOW() - INTERVAL '15 days', NOW() - INTERVAL '8 days', 89.99, 5.00, 8.55, 5.00, 98.54);

-- Sample order items for order 1
INSERT INTO order_items (order_id, product_name, quantity, price, color, size, image_url)
VALUES
(1, '經典圓領T恤', 1, 25.00, '海軍藍', 'L', 'https://lh3.googleusercontent.com/aida-public/AB6AXuDoMma-LHxb9hyXcpVZPP6J_7RlTnZgF6eoyx8Rnal-bTCIZXGoBfgpBxjd5bDPJm--V4kfLu2MnLVyNWCyAOb1vIPXPdZ1r6GllWqYAfe1Ftx0CkXqXND_nxAmcS37gRP9L_47YiElswhePgdQl5nIxYs9dSAJBRwatBFEWGaobMe2Q6voLQAXMsUaqtaDNP2HxkFwswDXh6qzooNhTEm0V1-TVjAp4VRmWkpl1pTIVHlw93CXRJ7vwRobgfZI6G1XDpUqxhY8DQ8'),
(1, '無線耳機', 1, 149.99, '黑色', NULL, 'https://lh3.googleusercontent.com/aida-public/AB6AXuCBbIHz1-Vj1rVnSYot1vcTY3Qppap_7AQwcZh1GMT9wsc5MRDsnro0ETG8sRyRxfBYEvJ8wSVQ-UFmgZv4F-JOM5Z9Hu_F-vsOJojx5nwHdg2OvHOZ3PJ9LItZZBcFDpi68jxOxrRgvc3ntlBhAziIzlh9xMFeQMeDOGcp3yRLi3quYinrZYUkvqp-7qGrm9XTQuCwy5VMRF_eCKq5jWXE8MfSsuMnG7W9cLdxxSlM945O8pKKWjSTY_4pzeYMlGBKS8ZxPxM-mbA');

-- Sample order items for order 2
INSERT INTO order_items (order_id, product_name, quantity, price, color, size, image_url)
VALUES
(2, '智能手錶', 1, 299.99, '銀色', NULL, NULL);

-- Sample order items for order 3
INSERT INTO order_items (order_id, product_name, quantity, price, color, size, image_url)
VALUES
(3, '運動水壺', 2, 44.995, '藍色', NULL, NULL);
