from unittest.mock import patch

from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings

from .models import Balade, ProfilUtilisateur, Publication
from .storage import VercelBlobStorage


@override_settings(
    STORAGES={
        'default': {
            'BACKEND': 'django.core.files.storage.FileSystemStorage',
        },
        'staticfiles': {
            'BACKEND': 'django.contrib.staticfiles.storage.StaticFilesStorage',
        },
    },
)
class ProfileIconTests(TestCase):
    def test_saved_avatar_is_used_in_navigation(self):
        user = get_user_model().objects.create_user(username='avatar-user')
        ProfilUtilisateur.objects.create(utilisateur=user, avatar='avatar_1')
        self.client.force_login(user)

        response = self.client.post('/profil/', {'avatar': 'avatar_2'}, follow=True)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            ProfilUtilisateur.objects.get(utilisateur=user).avatar,
            'avatar_2',
        )
        self.assertEqual(
            response.context['profile_icon'],
            'balades/images/avatars/Gemini_Generated_Image_dy95jcdy95jcdy95 (1).jpeg',
        )
        Publication.objects.create(
            auteur=user,
            texte='Une publication avec avatar.',
            description_photo='',
        )
        self.assertContains(response, 'href="/fil/"')
        self.assertContains(response, '/static/balades/images/icon-home.svg')

        response = self.client.get('/fil/')

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.context['profile_icon'],
            'balades/images/avatars/Gemini_Generated_Image_dy95jcdy95jcdy95 (1).jpeg',
        )
        self.assertContains(
            response,
            '/static/balades/images/avatars/Gemini_Generated_Image_dy95jcdy95jcdy95%20(1).jpeg',
        )
        self.assertNotContains(response, '/static/balades/images/icon-home.svg')

        response = self.client.get('/balades/')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'href="/fil/"')
        self.assertContains(response, '/static/balades/images/icon-home.svg')


@override_settings(
    STORAGES={
        'default': {
            'BACKEND': 'django.core.files.storage.FileSystemStorage',
        },
        'staticfiles': {
            'BACKEND': 'django.contrib.staticfiles.storage.StaticFilesStorage',
        },
    },
)
class PublicationPhotoTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(username='publication-user')
        self.client.force_login(self.user)

    def test_publication_without_photo_is_saved(self):
        response = self.client.post('/publications/nouvelle/', {
            'texte': 'Une publication sans photo.',
            'description_photo': '',
        })

        self.assertRedirects(response, '/')
        publication = Publication.objects.get(auteur=self.user)
        self.assertFalse(publication.photo)
        self.assertEqual(publication.description_photo, '')

        response = self.client.get('/fil/')
        self.assertNotContains(response, 'class="publication-photo"')

        response = self.client.get(f'/publications/{publication.pk}/photo/')
        self.assertEqual(response.status_code, 404)

    def test_invalid_image_is_rejected(self):
        response = self.client.post('/publications/nouvelle/', {
            'texte': 'Une publication avec un fichier invalide.',
            'description_photo': '',
            'photo': SimpleUploadedFile(
                'not-an-image.txt',
                b'not an image',
                content_type='text/plain',
            ),
        })

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Téléversez une image valide')
        self.assertFalse(Publication.objects.filter(auteur=self.user).exists())


@override_settings(
    STORAGES={
        'default': {
            'BACKEND': 'django.core.files.storage.FileSystemStorage',
        },
        'staticfiles': {
            'BACKEND': 'django.contrib.staticfiles.storage.StaticFilesStorage',
        },
    },
)
class BaladePhotoTests(TestCase):
    def test_balade_photo_is_rendered_in_catalogue(self):
        user = get_user_model().objects.create_user(username='balade-user')
        Balade.objects.create(
            titre='Balade avec photo',
            description='Une balade illustrée.',
            commune='Liège',
            distance_km='10.00',
            lien_trace='https://example.com/trace',
            auteur=user,
            statut=Balade.Statut.VALIDEE,
            photo='balades/test-photo.jpeg',
        )

        response = self.client.get('/balades/')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'class="walk-photo"')
        self.assertContains(response, '/media/balades/test-photo.jpeg')
        self.assertNotContains(response, '{{ balade.creee_le|date:"j F Y" }}')

    def test_catalogue_distance_filter_renders(self):
        response = self.client.get('/balades/', {'distance': 'lt5'})

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, '<option value="lt5" selected>')

    def test_catalogue_commune_filter_lists_only_validated_communes(self):
        user = get_user_model().objects.create_user(username='commune-user')
        for commune, statut in (
            ('Liège', Balade.Statut.VALIDEE),
            ('Liège', Balade.Statut.VALIDEE),
            ('Namur', Balade.Statut.EN_ATTENTE),
            ('Arlon', Balade.Statut.REFUSEE),
        ):
            Balade.objects.create(
                titre=f'Balade {commune} {statut}',
                description='Une balade de test.',
                commune=commune,
                distance_km='10.00',
                lien_trace='https://example.com/trace',
                auteur=user,
                statut=statut,
            )

        response = self.client.get('/balades/')

        self.assertEqual(response.status_code, 200)
        self.assertEqual(list(response.context['communes']), ['Liège'])
        self.assertContains(response, '<select id="commune" name="commune">')
        self.assertContains(response, 'Toutes les communes')


class VercelBlobStorageTests(TestCase):
    @patch('vercel.blob.sync.head_blob')
    def test_size_returns_blob_metadata_size(self, head_blob):
        head_blob.return_value.size = 1234

        size = VercelBlobStorage().size('https://example.com/photo.jpeg')

        self.assertEqual(size, 1234)
        head_blob.assert_called_once_with('https://example.com/photo.jpeg')
