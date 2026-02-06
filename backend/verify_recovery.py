from recovery import recover_system, RecoveryRequest

def test_recovery():
    print("Testing System Recovery Agent...")
    
    # 1. Retry Test (Timeout)
    req_retry = RecoveryRequest(
        error_message="Connection timeout 503",
        pipeline_stage="generation",
        retry_count=0
    )
    res = recover_system(req_retry)
    if res.action == "retry":
        print("✅ Retry Action Correct")
    else:
        print(f"❌ Retry Failed: Got {res.action}")
        exit(1)

    # 2. Fallback Test (Safety)
    req_fallback = RecoveryRequest(
        error_message="NSFW content detected by policy",
        pipeline_stage="qa",
        retry_count=1
    )
    res = recover_system(req_fallback)
    if res.action == "fallback":
        print("✅ Fallback Action Correct")
    else:
        print(f"❌ Fallback Failed: Got {res.action}")
        exit(1)

    # 3. Abort Test (Max Retries)
    req_abort = RecoveryRequest(
        error_message="Timeout",
        pipeline_stage="generation",
        retry_count=3
    )
    res = recover_system(req_abort)
    if res.action == "abort":
        print("✅ Max Retry Abort Correct")
    else:
        print(f"❌ Abort Failed: Got {res.action}")
        exit(1)

    # 4. Critical Error Abort
    req_crit = RecoveryRequest(
        error_message="Invalid API Key 401 Unauthorized",
        pipeline_stage="init",
        retry_count=0
    )
    res = recover_system(req_crit)
    if res.action == "abort":
         print("✅ Critical Error Abort Correct")
    else:
         print(f"❌ Critical Abort Failed: Got {res.action}")
         exit(1)

if __name__ == "__main__":
    test_recovery()
