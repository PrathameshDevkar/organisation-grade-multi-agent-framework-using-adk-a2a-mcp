CREATE TABLE projects (
    id SERIAL PRIMARY KEY,
    name TEXT NOT NULL,
    owner TEXT NOT NULL,
    status TEXT NOT NULL,          -- on_track | at_risk | delayed | done
    due_date DATE,
    last_update TEXT
);

CREATE TABLE complaints (
    id SERIAL PRIMARY KEY,
    customer TEXT NOT NULL,
    category TEXT NOT NULL,        -- payment_failure | delivery | login | other
    description TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT now(),
    resolved BOOLEAN DEFAULT FALSE
);

INSERT INTO projects (name, owner, status, due_date, last_update) VALUES
('Payment Gateway Revamp', 'Asha', 'at_risk', '2026-12-20', 'Vendor API delays'),
('Mobile App v2', 'Ravi', 'on_track', '2027-01-15', 'Beta shipped to testers'),
('Data Warehouse Migration', 'Meera', 'delayed', '2026-11-30', 'Schema mapping incomplete');

INSERT INTO complaints (customer, category, description, resolved) VALUES
('Acme Ltd', 'payment_failure', 'Card payment fails at checkout with timeout', FALSE),
('Globex', 'payment_failure', 'Refund not reflected after 7 days', FALSE),
('Initech', 'login', 'OTP not received', TRUE),
('Umbrella', 'payment_failure', 'Double charge on one order', FALSE);