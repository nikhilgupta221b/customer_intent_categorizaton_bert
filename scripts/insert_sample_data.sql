-- Use the created database
USE customer_support_db;

-- Insert some new, unseen queries into the customer_queries table
INSERT INTO customer_queries (query_text) VALUES
('Can I speak with a human agent about my issue?'), -- contact_human_agent
('I moved recently, can I update my shipping address for my order?'), -- change_shipping_address
('I need to modify the quantity of an item in my order.'), -- change_order
('How long will it take for my order to be delivered?'), -- delivery_period
('What’s your refund policy if I return the item within 10 days?'), -- check_refund_policy
('I want to log in with a different account. How do I switch?'), -- switch_account
('How can I update my phone number and email on my account?'), -- edit_account
('Do you offer express or same-day delivery options?'), -- delivery_options
('Where can I leave a review for the product I purchased?'), -- review
('How do I set my default shipping address in your system?'), -- set_up_shipping_address
('Can you send me the invoice for my recent order?'), -- check_invoice
('My package hasn’t arrived yet. Can you help me track it?'), -- track_order
('I need a copy of the invoice for order #12345.'), -- get_invoice
('How do I place a new order on your website?'), -- place_order
('Please delete my account permanently.'), -- delete_account
('I’d like to request a refund for a defective item.'), -- get_refund
('Is there any update on the refund I requested last week?'), -- track_refund
('I’m having trouble registering on your site. Can you help?'), -- registration_problems
('My payment failed during checkout. What should I do?'), -- payment_issue
('Is there a cancellation fee if I cancel after shipping?'), -- check_cancellation_fee
('Which payment methods are supported on your platform?'), -- check_payment_methods
('I want to create an account to start shopping.'), -- create_account
('I need to cancel my order before it ships.'), -- cancel_order
('Can I get help from customer service about a damaged item?'), -- contact_customer_service
('I’m not happy with the service I received. Where can I file a complaint?'), -- complaint
('How do I sign up for your email newsletter?'), -- newsletter_subscription
('I forgot my password. How can I recover it?'); -- recover_password
