from app.models.task import Task


class TaskRepository:

    @staticmethod
    def create(
        db,
        task,
    ):

        db.add(task)
        db.commit()
        db.refresh(task)

        return task