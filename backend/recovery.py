from models import RecoveryRequest, RecoveryResponse

def recover_system(request: RecoveryRequest) -> RecoveryResponse:
    """
    Decides on a recovery action based on the error and stage.
    """
    
    error_msg = request.error_message.lower()
    stage = request.pipeline_stage.lower()
    
    # 1. Abort Conditions (Max Retries or Critical Errors)
    if request.retry_count >= 3:
         return RecoveryResponse(action="abort", instruction="Max retries reached. Human intervention required.")
         
    if "api key" in error_msg or "unauthorized" in error_msg or "payment" in error_msg:
        return RecoveryResponse(action="abort", instruction="Critical authentication/billing error. Cannot retry.")

    # 2. Fallback Conditions (Content/Logic Errors)
    # If standard generation failed due to content filters or complexity, degrade gracefullly.
    if "nsfw" in error_msg or "safety" in error_msg or "policy" in error_msg:
        return RecoveryResponse(
            action="fallback", 
            instruction="Switch to 'safe_mode' prompt presets. Remove risky keywords."
        )
        
    if "resolution" in error_msg or "memory" in error_msg:
        return RecoveryResponse(
             action="fallback",
             instruction="Reduce resolution to 512x512 or decrease batch size."
        )

    # 3. Retry Conditions (Transient Errors)
    # Network, timeouts, rate limits
    if "timeout" in error_msg or "connection" in error_msg or "503" in error_msg or "429" in error_msg:
         return RecoveryResponse(
             action="retry",
             instruction="Wait 5 seconds (exponential backoff) and retry request."
         )

    # Default: Abort if unknown error type to be safe, or Retry if it seems generic?
    # For robust production, if we don't know why it failed, retrying once might help, but let's be strict.
    # Actually, often 'internal error' implies transient. Let's retry once.
    if request.retry_count == 0:
        return RecoveryResponse(action="retry", instruction="Generic error. Retry once.")
        
    return RecoveryResponse(action="abort", instruction="Unknown error persisted.")
