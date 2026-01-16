import importlib.util
import os
import logging
import inspect

logger = logging.getLogger("SecondMe-Utils")

async def run_skill_func(skill_path: str, function_name: str, args: dict):
    """
    Dynamically loads and runs a python function from skills directory.
    Format: skill_path='memo_skills' (or 'skills.memo_skills'), function_name='save_to_inbox'
    """
    try:
        module_name = skill_path
        # Normalize module name
        if not module_name.startswith("skills.") and not module_name.startswith("server."):
            # Try to see if it's a file in skills/
            if os.path.exists(os.path.join(os.getcwd(), "skills", f"{module_name}.py")):
                module_name = f"skills.{module_name}"
            # Or just assume it checks python path
        
        # Import the module
        try:
            module = importlib.import_module(module_name)
        except ImportError:
            # Fallback to file path loading if needed (e.g. for dynamic plugins not in package)
             path = os.path.join(os.getcwd(), module_name.replace(".", "/") + ".py")
             spec = importlib.util.spec_from_file_location(module_name, path)
             if spec and spec.loader:
                 module = importlib.util.module_from_spec(spec)
                 spec.loader.exec_module(module)
             else:
                 raise

        func = getattr(module, function_name)
        
        if inspect.iscoroutinefunction(func):
            return await func(**args)
        else:
            return func(**args)
            
    except Exception as e:
        logger.error(f"Error running skill {skill_path}.{function_name}: {e}")
        raise e
