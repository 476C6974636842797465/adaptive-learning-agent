-- Adaptive Learning Agent Schema

CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

CREATE TABLE learners (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL,
    current_level TEXT DEFAULT 'beginner',
    knowledge_state JSONB DEFAULT '{}',
    learning_style TEXT,
    created_at TIMESTAMPTZ DEFAULT NOW(),
    updated_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE lessons (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    topic TEXT NOT NULL,
    difficulty TEXT NOT NULL,
    content_type TEXT NOT NULL,
    content JSONB NOT NULL,
    prerequisites TEXT[] DEFAULT '{}',
    estimated_minutes INT DEFAULT 15,
    embedding VECTOR(1536),
    created_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE assessments (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    learner_id UUID REFERENCES learners(id) ON DELETE CASCADE,
    lesson_id UUID REFERENCES lessons(id) ON DELETE SET NULL,
    score FLOAT NOT NULL CHECK (score >= 0 AND score <= 1),
    time_spent_seconds INT,
    responses JSONB DEFAULT '[]',
    mastery_update JSONB,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE chat_history (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    learner_id UUID REFERENCES learners(id) ON DELETE CASCADE,
    role TEXT NOT NULL,
    content TEXT NOT NULL,
    metadata JSONB DEFAULT '{}',
    created_at TIMESTAMPTZ DEFAULT NOW()
);

-- Indexes
CREATE INDEX idx_assessments_learner ON assessments(learner_id);
CREATE INDEX idx_assessments_created ON assessments(created_at DESC);
CREATE INDEX idx_lessons_topic ON lessons(topic);
CREATE INDEX idx_lessons_difficulty ON lessons(difficulty);
CREATE INDEX idx_chat_history_learner ON chat_history(learner_id, created_at DESC);

-- RLS Policies
ALTER TABLE learners ENABLE ROW LEVEL SECURITY;
ALTER TABLE assessments ENABLE ROW LEVEL SECURITY;
ALTER TABLE chat_history ENABLE ROW LEVEL SECURITY;
