from django.core.exceptions import ValidationError


MAX_PHOTO_SIZE = 8 * 1024 * 1024


def validate_photo_size(photo):
    if photo.size > MAX_PHOTO_SIZE:
        raise ValidationError('La photo doit faire 8 Mo maximum.')
