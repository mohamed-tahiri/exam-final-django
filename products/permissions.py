from rest_framework.permissions import BasePermission, SAFE_METHODS

class IsOwnerOrReadOnly(BasePermission):
    """
    Permission personnalisée :
    - Lecture seule pour tous (GET, HEAD, OPTIONS)
    - Écriture uniquement pour le propriétaire de l'objet
    """
    def has_object_permission(self, request, view, obj):
        # Autoriser les méthodes "sûres" pour tous
        if request.method in SAFE_METHODS:
            return True
        
        # Autoriser l'écriture seulement si l'utilisateur est propriétaire
        return getattr(obj, "user_id", None) == getattr(request.user, "id", None)
