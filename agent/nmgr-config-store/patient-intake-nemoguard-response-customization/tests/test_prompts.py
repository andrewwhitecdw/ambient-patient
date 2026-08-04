import yaml
from pathlib import Path

PROMPTS_YML = Path(__file__).resolve().parent.parent / "prompts.yml"

# Known prompts and the template variables their content must contain.
REQUIRED_TEMPLATE_VARIABLES = {
    "content_safety_check_input $model=content_safety": ["{{ user_input }}"],
    "content_safety_check_output $model=content_safety": [
        "{{ user_input }}",
        "{{ bot_response }}",
    ],
}

EXPECTED_OUTPUT_PARSERS = {
    "content_safety_check_input $model=content_safety": "nemoguard_parse_prompt_safety",
    "content_safety_check_output $model=content_safety": "nemoguard_parse_response_safety",
}


def test_prompts_yaml():
    with PROMPTS_YML.open() as f:
        data = yaml.safe_load(f)

    assert "prompts" in data, "prompts.yml must contain a 'prompts' key"
    prompts = data["prompts"]
    assert isinstance(prompts, list) and prompts, "prompts list must not be empty"

    seen_tasks = set()
    for prompt in prompts:
        for field in ("task", "content", "output_parser", "max_tokens"):
            assert field in prompt, f"prompt missing required field: {field}"
            assert prompt[field], f"prompt field {field} must not be empty"

        assert isinstance(prompt["max_tokens"], int) and prompt["max_tokens"] > 0

        task = prompt["task"]
        assert task not in seen_tasks, f"duplicate task: {task}"
        seen_tasks.add(task)

        if task in EXPECTED_OUTPUT_PARSERS:
            assert prompt["output_parser"] == EXPECTED_OUTPUT_PARSERS[task], (
                f"{task} output_parser must be {EXPECTED_OUTPUT_PARSERS[task]!r}"
            )

        for placeholder in REQUIRED_TEMPLATE_VARIABLES.get(task, []):
            assert placeholder in prompt["content"], (
                f"{task} must contain placeholder {placeholder!r}"
            )
