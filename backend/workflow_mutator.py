from models import PromptResponse
from typing import Dict, Any

def mutate_workflow(workflow: Dict[str, Any], prompt_data: PromptResponse) -> Dict[str, Any]:
    """
    Mutates a ComfyUI workflow JSON by injecting prompt data into specific nodes.
    Target nodes are identified by their `_meta.title`.
    
    Injections:
    - "Positive Prompt" -> inputs.text
    - "Negative Prompt" -> inputs.text
    - "KSampler" -> inputs.seed
    - "Empty Latent Image" -> inputs.width, inputs.height
    """
    
    mutated_workflow = workflow.copy()
    
    # Parse resolution
    try:
        width_str, height_str = prompt_data.resolution.split('x')
        width = int(width_str)
        height = int(height_str)
    except ValueError:
        width, height = 1024, 1024 # Default fallback

    for node_id, node in mutated_workflow.items():
        if not isinstance(node, dict):
            continue
            
        meta_title = node.get("_meta", {}).get("title", "")
        inputs = node.get("inputs", {})
        
        # Inject Positive Prompt
        if meta_title == "Positive Prompt":
            # Some text nodes use "text", some "text_g", "string", etc. 
            # Standard CLIP Text Encode usually uses "text".
            # We will attempt to set "text" if present, or "text_g"/"text_l" for SDXL.
            # For simplicity based on standard workflows: "text"
            if "text" in inputs:
                inputs["text"] = prompt_data.positive_prompt
        
        # Inject Negative Prompt
        elif meta_title == "Negative Prompt":
            if "text" in inputs:
                inputs["text"] = prompt_data.negative_prompt
                
        # Inject Seed (KSampler)
        # Note: Some nodes call it "seed", others "noise_seed"
        elif "KSampler" in meta_title or meta_title == "KSampler":
            if "seed" in inputs:
                inputs["seed"] = prompt_data.seed
            elif "noise_seed" in inputs:
                inputs["noise_seed"] = prompt_data.seed
                
        # Inject Resolution (Empty Latent Image)
        elif meta_title == "Empty Latent Image":
            if "width" in inputs:
                inputs["width"] = width
            if "height" in inputs:
                inputs["height"] = height
                
    return mutated_workflow
