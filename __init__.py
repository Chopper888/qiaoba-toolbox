from .nodes.resolution_selector import QBResolutionSelector

NODE_CLASS_MAPPINGS = {
    "QBResolutionSelector": QBResolutionSelector,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "QBResolutionSelector": "QB分辨率选择器",
}

__all__ = ['NODE_CLASS_MAPPINGS', 'NODE_DISPLAY_NAME_MAPPINGS']
