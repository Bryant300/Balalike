from .avatar import AVATAR_IMAGES, PROFILE_ICON
from .models import ProfilUtilisateur


def profile_icon(request):
    avatar = ''
    if request.user.is_authenticated:
        avatar = ProfilUtilisateur.objects.filter(
            utilisateur=request.user,
        ).values_list('avatar', flat=True).first() or ''
    return {'profile_icon': AVATAR_IMAGES.get(avatar, PROFILE_ICON)}
