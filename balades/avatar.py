AVATAR_IMAGES = {
    'avatar_1': 'balades/images/avatars/Gemini_Generated_Image_dy95jcdy95jcdy95.jpeg',
    'avatar_2': 'balades/images/avatars/Gemini_Generated_Image_dy95jcdy95jcdy95 (1).jpeg',
    'avatar_3': 'balades/images/avatars/Gemini_Generated_Image_dy95jcdy95jcdy95 (2).jpeg',
}
PROFILE_ICON = 'balades/images/profile-icon.png'


def avatar_image(avatar):
    return AVATAR_IMAGES.get(avatar, PROFILE_ICON)
