from django.shortcuts import redirect
from django.urls import reverse


class LoginObrigatorioMiddleware:
    """Só deixa acessar o sistema quem tem sessão ativa (usuário logado)."""

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        liberadas = [reverse('entrar'), reverse('cadastro'), reverse('sair')]
        e_admin_ou_static = request.path.startswith(('/admin/', '/static/'))

        if (
            not request.user.is_authenticated
            and request.path not in liberadas
            and not e_admin_ou_static
        ):
            return redirect(f"{reverse('entrar')}?next={request.path}")

        return self.get_response(request)