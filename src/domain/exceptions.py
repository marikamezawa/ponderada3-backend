class DomainException(Exception):
    """Exceção base do domínio"""
    pass


class CampoObrigatorioException(DomainException):
    """Exceção quando um campo obrigatório está faltando"""
    pass


class TipoInvalidoException(DomainException):
    """Exceção quando o tipo de figurinha é inválido"""
    pass


class PosicaoInvalidaException(DomainException):
    """Exceção quando a posição do jogador é inválida"""
    pass


class FigurinhaNotFoundException(DomainException):
    """Exceção quando uma figurinha não é encontrada"""
    pass
