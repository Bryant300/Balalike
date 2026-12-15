from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.core.paginator import Paginator
from django.db.models import Q
from django.http import FileResponse, Http404
from django.views.decorators.http import require_GET
from django.shortcuts import get_object_or_404, redirect, render
from PIL import Image, UnidentifiedImageError

from .avatar import AVATAR_IMAGES, PROFILE_ICON, avatar_image
from .forms import AvatarProfilForm, PublicationForm
from .models import AVATAR_CHOICES, Balade, ProfilUtilisateur, Publication


def catalogue(request):
    balades = Balade.objects.filter(statut=Balade.Statut.VALIDEE)
    communes = (
        balades
        .values_list('commune', flat=True)
        .distinct()
        .order_by('commune')
    )
    commune = request.GET.get('commune', '').strip()
    distance = request.GET.get('distance', '').strip()
    if commune:
        balades = balades.filter(commune__icontains=commune)
    if distance:
        tranches = {
            'lt5': {'distance_km__lt': 5},
            '5-10': {'distance_km__gte': 5, 'distance_km__lt': 10},
            '10-15': {'distance_km__gte': 10, 'distance_km__lt': 15},
            'gte15': {'distance_km__gte': 15},
        }
        if distance in tranches:
            balades = balades.filter(**tranches[distance])
        else:
            # Keep supporting bookmarked URLs that used the former max-distance field.
            try:
                balades = balades.filter(distance_km__lte=float(distance))
            except ValueError:
                distance = ''
    return render(request, 'balades/accueil.html', {
        'balades': balades,
        'communes': communes,
        'commune': commune,
        'distance': distance,
    })


def accueil(request):
    """Show the member feed at the homepage and the public catalog to visitors."""
    if request.user.is_authenticated:
        return fil(request)
    return catalogue(request)


@login_required
def fil(request):
    publications = Publication.objects.filter(
        Q(balade__isnull=True) | Q(balade__statut=Balade.Statut.VALIDEE),
    ).select_related('auteur', 'auteur__profil_balalike', 'balade')
    page = Paginator(publications, 12).get_page(request.GET.get('page'))
    for publication in page.object_list:
        profil = getattr(publication.auteur, 'profil_balalike', None)
        publication.author_avatar = avatar_image(profil.avatar if profil else '')
    return render(request, 'balades/fil.html', {'page': page})


@login_required
def creer_publication(request):
    form = PublicationForm(request.POST or None, request.FILES or None)
    if request.method == 'POST' and form.is_valid():
        publication = form.save(commit=False)
        publication.auteur = request.user
        publication.save()
        return redirect('accueil')
    return render(request, 'balades/publication_form.html', {
        'form': form,
        'has_balades': form.fields['balade'].queryset.exists(),
    })


@login_required
def profil(request):
    profil_utilisateur, _ = ProfilUtilisateur.objects.get_or_create(utilisateur=request.user)
    form = AvatarProfilForm(request.POST or None, instance=profil_utilisateur)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('profil')

    avatars = [{
        'value': '',
        'label': 'Icône officielle Balalike',
        'image': PROFILE_ICON,
        'selected': not profil_utilisateur.avatar,
    }]
    avatars.extend(
        {
            'value': value,
            'label': label,
            'image': AVATAR_IMAGES[value],
            'selected': profil_utilisateur.avatar == value,
        }
        for value, label in AVATAR_CHOICES
    )
    publications = Publication.objects.filter(auteur=request.user).select_related('balade')
    balades = Balade.objects.filter(auteur=request.user)
    return render(request, 'balades/profil.html', {
        'form': form,
        'avatars': avatars,
        'avatar_actuel': AVATAR_IMAGES.get(profil_utilisateur.avatar, PROFILE_ICON),
        'avatar_personnalise': bool(profil_utilisateur.avatar),
        'publications': publications,
        'balades': balades,
    })


@login_required
@require_GET
def publication_photo(request, pk):
    publication = get_object_or_404(
        Publication.objects.filter(
            Q(balade__isnull=True)
            | Q(balade__statut=Balade.Statut.VALIDEE)
            | Q(auteur=request.user)
        ),
        pk=pk,
    )
    if not publication.photo:
        raise Http404('Photo introuvable.')
    try:
        photo = publication.photo.open('rb')
        with Image.open(photo) as image:
            content_type = Image.MIME.get(image.format, 'application/octet-stream')
        photo.seek(0)
    except (OSError, UnidentifiedImageError) as error:
        if 'photo' in locals():
            photo.close()
        raise Http404('Photo introuvable.') from error

    response = FileResponse(photo, content_type=content_type)
    response['Cache-Control'] = 'private, no-store'
    response['X-Content-Type-Options'] = 'nosniff'
    return response


def inscription(request):
    if request.user.is_authenticated:
        return redirect('accueil')
    form = UserCreationForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.save()
        login(request, user)
        return redirect('accueil')
    return render(request, 'registration/inscription.html', {'form': form})
