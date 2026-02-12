
CREATE TABLE users(
    id SERIAL PRIMARY KEY,
    email TEXT UNIQUE,
    password_hash TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE journal_entries(
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id),
    content TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE emotion_analysis(
    id SERIAL PRIMARY KEY,
    entry_id INTEGER REFERENCES journal_entries(id),
    joy FLOAT,
    sadness FLOAT,
    anger FLOAT,
    fear FLOAT,
    surprise FLOAT,
    confidence FLOAT
);

CREATE TABLE risk_assessment(
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id),
    risk_score FLOAT,
    risk_level TEXT,
    date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
