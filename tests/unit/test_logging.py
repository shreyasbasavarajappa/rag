import logging

from rag_eval.core.logging import setup_logging


def test_setup_logging_respects_level(caplog):
    setup_logging(level="WARNING")
    logger = logging.getLogger("rag_eval.test")

    with caplog.at_level(logging.WARNING, logger="rag_eval.test"):
        logger.debug("should not appear")
        logger.warning("should appear")

    messages = [r.message for r in caplog.records]
    assert "should appear" in messages
    assert "should not appear" not in messages