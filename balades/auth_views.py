from django.contrib.auth.views import LoginView
from django.urls import reverse


class BalalikeLoginView(LoginView):
    template_name = 'registration/login.html'

    def get_success_url(self):
        redirect_to = self.get_redirect_url()
        if redirect_to:
            return redirect_to
        if self.request.user.is_staff:
            return reverse('admin:index')
        return super().get_success_url()
