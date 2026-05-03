from backend.app.services.knowledge_tracer import KnowledgeTracer, BKTParams

def test_bkt_mastery_increases_with_correct():
    tracer = KnowledgeTracer()
    mastery = tracer.estimate_mastery([True, True, True, True, True])
    assert mastery > 0.8

def test_bkt_mastery_decreases_with_incorrect():
    tracer = KnowledgeTracer()
    mastery = tracer.estimate_mastery([False, False, False, False, False])
    assert mastery < 0.3

def test_bkt_mixed_responses():
    tracer = KnowledgeTracer()
    m1 = tracer.estimate_mastery([True, False, True, True])
    m2 = tracer.estimate_mastery([False, True, False, False])
    assert m1 > m2
