# Skip nbval cells with plain text output, notably Matplotlib figures
def pytest_collectstart(collector):
    if collector.fspath and collector.fspath.ext == '.ipynb':
        collector.skip_compare += 'text/plain',