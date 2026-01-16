import yaml
import os
import logging
from typing import Dict, Any, List
from server.utils import run_skill_func

logger = logging.getLogger("SecondMe-Engine")

class WorkflowEngine:
    def __init__(self, workflows_dir: str = "workflows"):
        self.workflows_dir = workflows_dir

    def load_workflow(self, name: str) -> Dict[str, Any]:
        """Loads a workflow definition from YAML."""
        path = os.path.join(self.workflows_dir, f"{name}.yaml")
        if not os.path.exists(path):
            raise FileNotFoundError(f"Workflow file not found: {path}")
            
        with open(path, "r", encoding="utf-8") as f:
            return yaml.safe_load(f)

    async def execute_workflow(self, name: str, input_data: Dict[str, Any] = {}):
        """Executes a workflow by name."""
        try:
            workflow = self.load_workflow(name)
            steps = workflow.get("steps", [])
            
            context = {"input": input_data, "results": []}
            
            logger.info(f"Starting workflow: {name}")
            
            for i, step in enumerate(steps):
                step_result = await self._execute_step(step, context)
                context["results"].append(step_result)
                
            logger.info(f"Workflow {name} completed.")
            return context
            
        except Exception as e:
            logger.error(f"Workflow execution failed: {e}")
            raise e

    async def _execute_step(self, step: Dict[str, Any], context: Dict[str, Any]):
        """Executes a single step."""
        skill_ref = step.get("skill")
        args_template = step.get("args", {})
        
        # Resolve template variables
        resolved_args = self._resolve_args(args_template, context)
        
        # Parse skill ref "module.function"
        if "." not in skill_ref:
            raise ValueError(f"Invalid skill reference: {skill_ref}")
            
        module_name, func_name = skill_ref.rsplit(".", 1)
        
        result = await run_skill_func(module_name, func_name, resolved_args)
        return result

    def _resolve_args(self, args: Dict, context: Dict):
        """Simple template resolution."""
        resolved = {}
        for k, v in args.items():
            if isinstance(v, str) and "{{" in v:
                # Very basic replacement
                for ctx_k, ctx_v in context["input"].items():
                    placeholder = f"{{{{input.{ctx_k}}}}}"
                    if placeholder in v:
                        v = v.replace(placeholder, str(ctx_v))
            resolved[k] = v
        return resolved
