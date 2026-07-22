from app.database.connection import Database


class ProfileService:

    @staticmethod
    def get_profile(email):

        cursor = Database.get_cursor()

        cursor.execute(
            """
            SELECT

                customer_name,

                customer_email,

                COUNT(*),

                SUM(
                    CASE
                        WHEN status='Completed'
                        THEN 1
                        ELSE 0
                    END
                ),

                SUM(
                    CASE
                        WHEN status='Waiting Human Approval'
                        THEN 1
                        ELSE 0
                    END
                ),

                MAX(created_at)

            FROM tickets

            WHERE customer_email=%s

            GROUP BY

                customer_name,

                customer_email
            """,
            (email,),
        )

        return cursor.fetchone()