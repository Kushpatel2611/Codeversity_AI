from workflow_mutator import mutate_workflow
from models import PromptResponse

def test_workflow_mutation():
    print("Testing Workflow Mutation Agent...")
    
    # Mock Prompt Data
    prompt_data = PromptResponse(
        positive_prompt="A beautiful sunset",
        negative_prompt="darkness, bad quality",
        seed=123456789,
        resolution="512x768"
    )
    
    # Mock Workflow JSON (simplified structure of ComfyUI)
    mock_workflow = {
        "1": {
            "inputs": {"text": "default positive"},
            "_meta": {"title": "Positive Prompt"}
        },
        "2": {
            "inputs": {"text": "default negative"},
            "_meta": {"title": "Negative Prompt"}
        },
        "3": {
            "inputs": {"seed": 0, "steps": 20},
            "_meta": {"title": "KSampler"}
        },
        "4": {
            "inputs": {"width": 1024, "height": 1024},
            "_meta": {"title": "Empty Latent Image"}
        },
        "5": {
            "inputs": {"filename": "output.png"},
            "_meta": {"title": "Save Image"}
        }
    }
    
    # Run Mutation
    mutated = mutate_workflow(mock_workflow, prompt_data)
    
    # Validate Injections
    
    # 1. Positive Prompt
    if mutated["1"]["inputs"]["text"] == "A beautiful sunset":
        print("✅ Positive Prompt Injected")
    else:
        print(f"❌ Positive Prompt Failed: {mutated['1']['inputs']['text']}")
        exit(1)

    # 2. Negative Prompt
    if mutated["2"]["inputs"]["text"] == "darkness, bad quality":
        print("✅ Negative Prompt Injected")
    else:
        print(f"❌ Negative Prompt Failed")
        exit(1)

    # 3. Seed
    if mutated["3"]["inputs"]["seed"] == 123456789:
        print("✅ Seed Injected")
    else:
         print(f"❌ Seed Failed")
         exit(1)

    # 4. Resolution
    if mutated["4"]["inputs"]["width"] == 512 and mutated["4"]["inputs"]["height"] == 768:
        print("✅ Resolution Injected")
    else:
        print(f"❌ Resolution Failed: {mutated['4']['inputs']}")
        exit(1)

    # 5. Preservation
    if mutated["5"]["inputs"]["filename"] == "output.png":
        print("✅ Unrelated Node Preserved")
    else:
        print("❌ Preservation Failed")
        exit(1)

if __name__ == "__main__":
    test_workflow_mutation()
