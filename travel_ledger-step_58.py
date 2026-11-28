# === Stage 58: Добавь простую систему пользовательских представлений списка ===
# Project: TravelLedger
class ViewSystem:
    def __init__(self, items, get_id):
        self.items = items
        self.get_id = get_id
        self._view_id = 0
        self.views = {}

    def create_view(self, name, predicate=None):
        vid = self._view_id
        self._view_id += 1
        self.views[vid] = {"name": name, "predicate": predicate, "items": []}
        if predicate:
            self.views[vid]["items"] = [i for i in self.items if predicate(i)]
        return vid

    def delete_view(self, vid):
        if vid in self.views:
            del self.views[vid]

    def get_view(self, vid):
        return self.views.get(vid)

    def get_view_name(self, vid):
        view = self.views.get(vid)
        return view["name"] if view else None

    def get_view_items(self, vid):
        view = self.views.get(vid)
        return list(view["items"]) if view else []

    def list_views(self):
        return list(self.views.keys())
