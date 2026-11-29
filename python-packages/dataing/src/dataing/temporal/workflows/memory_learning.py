"""A durable background consumer of the canonical knowledge outbox."""

from datetime import timedelta

from temporalio import workflow
from temporalio.common import RetryPolicy
from temporalio.exceptions import ActivityError


@workflow.defn
class MemoryLearningWorkflow:
    """Drain approved knowledge delivery independently of investigation completion."""

    @workflow.run
    async def run(self) -> None:
        """Keep retries durable and periodically bound workflow history."""
        for _ in range(100):
            try:
                count = await workflow.execute_activity(
                    "deliver_knowledge_outbox",
                    result_type=int,
                    start_to_close_timeout=timedelta(minutes=35),
                    heartbeat_timeout=timedelta(seconds=45),
                    retry_policy=RetryPolicy(maximum_attempts=3),
                )
            except ActivityError:
                workflow.logger.warning("Knowledge delivery paused until the next sweep")
                count = 0
            await workflow.sleep(timedelta(seconds=1 if count == 10 else 30))
        workflow.continue_as_new()
