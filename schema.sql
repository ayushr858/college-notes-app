CREATE TABLE "user" (
    id SERIAL PRIMARY KEY,
    username VARCHAR(64) UNIQUE NOT NULL,
    email VARCHAR(120) UNIQUE NOT NULL,
    password_hash VARCHAR(256),
    is_admin BOOLEAN DEFAULT FALSE
);

CREATE TABLE document (
    id SERIAL PRIMARY KEY,
    title VARCHAR(140),
    subject VARCHAR(100),
    semester VARCHAR(20),
    branch VARCHAR(50),
    unit_chapter VARCHAR(100),
    professor VARCHAR(100),
    resource_type VARCHAR(50),
    file_path VARCHAR(200),
    file_type VARCHAR(10),
    extracted_text TEXT,
    tags VARCHAR(200),
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    user_id INTEGER REFERENCES "user"(id),
    is_approved BOOLEAN DEFAULT FALSE,
    download_count INTEGER DEFAULT 0
);

CREATE INDEX ix_document_subject ON document(subject);
CREATE INDEX ix_document_timestamp ON document(timestamp);

-- Full Text Search Index (PostgreSQL)
-- CREATE INDEX ix_document_extracted_text ON document USING GIN(to_tsvector('english', extracted_text));

CREATE TABLE rating (
    id SERIAL PRIMARY KEY,
    score INTEGER,
    user_id INTEGER REFERENCES "user"(id),
    document_id INTEGER REFERENCES document(id),
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE report (
    id SERIAL PRIMARY KEY,
    reason VARCHAR(200),
    document_id INTEGER REFERENCES document(id),
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    resolved BOOLEAN DEFAULT FALSE
);
