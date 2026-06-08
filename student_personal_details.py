import psycopg2 as pg
from psycopg2.extras import RealDictCursor
from datetime import date

class PersonalDetail:
    def __init__(self):
        self.dsn = "postgresql://avnadmin:AVNS_WQdAbZsnh1HqQ8mRw0F@scholarship-application-aadhilahmed-b957.l.aivencloud.com:23341/defaultdb"

    def get_connection(self):
        return pg.connect(
            dsn = self.dsn,
            cursor_factory = RealDictCursor
        )
    
    def create_student_personal_details(
            self,
            first_name: str,
            last_name: str,
            family_name: str,
            date_of_birth: date,
            gender: str,
            mobile_number: str
    ):
        sql = """
            INSERT INTO student_personal_details(first_name, last_name, family_name,
            date_of_birth, gender, mobile_number)
            VALUES(
                %(first_name)s,
                %(last_name)s,
                %(family_name)s,
                %(date_of_birth)s,
                %(gender)s,
                %(mobile_number)s
            )
            RETURNING *;
        """

        with self.get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    sql,
                    vars={
                        "first_name": first_name,
                        "last_name": last_name,
                        "family_name": family_name,
                        "date_of_birth": date_of_birth,
                        "gender": gender,
                        "mobile_number": mobile_number
                    }
                )

                student_personal_details = cur.fetchone()

                return dict(student_personal_details)
    
    def list_student_personal_details(self):
        sql = """
            SELECT * FROM student_personal_details
        """

        with self.get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(sql)

                return cur.fetchall()
            
    def get_student_personal_details(
            self,
            student_id: int
    ):
        sql = """
            SELECT * FROM student_personal_details
            WHERE student_id = %(student_id)s
        """

        with self.get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    sql,
                    vars={
                        "student_id": student_id
                    }
                )

                student_personal_details_by_id = cur.fetchone()

                return dict(student_personal_details_by_id)
            
    def update_student_personal_details(
            self,
            student_id: int,
            first_name: str,
            last_name: str,
            family_name: str,
            date_of_birth: date,
            gender: str,
            mobile_number: str
    ):
        sql = """
            UPDATE student_personal_details
            SET
                first_name = %(first_name)s,
                last_name = %(last_name)s,
                family_name = %(family_name)s,
                date_of_birth = %(date_of_birth)s,
                gender = %(gender)s,
                mobile_number = %(mobile_number)s
            WHERE student_id = %(student_id)s
            RETURNING *;
        """

        with self.get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    sql,
                    vars={
                        "student_id": student_id,
                        "first_name": first_name,
                        "last_name": last_name,
                        "family_name": family_name,
                        "date_of_birth": date_of_birth,
                        "gender": gender,
                        "mobile_number": mobile_number
                    }
                )

                updated_student_personal_details = cur.fetchone()

                return dict(updated_student_personal_details)
            
    