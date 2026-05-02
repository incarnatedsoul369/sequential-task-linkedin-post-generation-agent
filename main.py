from core.orchestrator.post_orchestration import OrchestratorWorkflow

workflow = OrchestratorWorkflow()
result = workflow.run()

print("\nFinal Post:\n")
print(result)