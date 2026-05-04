import sys
import time
import threading


class Spinner:
    """Indicador de carregamento para o terminal."""

    def __init__(self, mensagem="Buscando"):
        self._mensagem = mensagem
        self._rodando = False
        self._thread = None

    def _animar(self):
        chars = "⠋⠙⠹⠸⠼⠴⠦⠧⠇⠏"
        i = 0
        while self._rodando:
            sys.stdout.write(f"\r{chars[i]} {self._mensagem}...")
            sys.stdout.flush()
            time.sleep(0.1)
            i = (i + 1) % len(chars)
        # Limpa a linha do spinner quando para
        sys.stdout.write(f"\r{' ' * (len(self._mensagem) + 5)}\r")
        sys.stdout.flush()

    def start(self):
        self._rodando = True
        self._thread = threading.Thread(target=self._animar, daemon=True)
        self._thread.start()

    def stop(self):
        self._rodando = False
        if self._thread:
            self._thread.join()