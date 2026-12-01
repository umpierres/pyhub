class PyHubError(Exception):
    pass

class RepoJaExisteError(PyHubError):
    pass

class BranchJaExisteError(PyHubError):
    pass

class BranchNaoEncontradaError(PyHubError):
    pass

class CommitNaoEncontradoErrorr(PyHubError):
    pass