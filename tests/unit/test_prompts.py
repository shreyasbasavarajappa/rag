from rag_eval.generation.prompts import PromptVersion, build_prompt


def test_build_prompt_includes_context_and_question():
    prompt = build_prompt(question="What is the rate limit?", context="[1] some context")

    assert "What is the rate limit?" in prompt
    assert "[1] some context" in prompt
    assert "I don't know" in prompt


def test_build_prompt_is_versioned():
    v1 = build_prompt(question="q", context="c", version=PromptVersion.V1)
    assert v1  # exists and non-empty; future versions would differ in wording
