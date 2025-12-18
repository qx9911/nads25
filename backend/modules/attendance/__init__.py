import importlib
import pkgutil
import backend.modules


def load_modules(app):
    for _, module_name, _ in pkgutil.iter_modules(backend.modules.__path__):
        try:
            print(f"[MODULE] loading: {module_name}")
            module = importlib.import_module(
                f"backend.modules.{module_name}.module"
            )

            if hasattr(module, "init_app"):
                module.init_app(app)
                print(f"[MODULE] registered: {module_name}")

        except Exception as e:
            print(f"[MODULE] load error: {module_name} -> {e}")
