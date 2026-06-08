import psycopg2 as pg
from psycopg2.extras import RealDictCursor

class ParentalDetail:
    def __init__(self):
        self.dsn = "postgresql://avnadmin:AVNS_WQdAbZsnh1HqQ8mRw0F@scholarship-application-aadhilahmed-b957.l.aivencloud.com:23341/defaultdb"

    def get_connection(self):
        return pg.connect(
            dsn = self.dsn,
            cursor_factory = RealDictCursor
        )
    
    def create_student_parental_details(
            self,
            father_name: str,
            mother_name: str,
            parent_or_guardian_mobile_number: str,
            address_line: str,
            city: str,
            district: str,
            pincode: str
    ):
        sql = """
            INSERT INTO student_parental_details(father_name, mother_name,
            parent_or_guardian_mobile_number, address_line, city,
            district, pincode)
            VALUES(
                %(father_name)s,
                %(mother_name)s,
                %(parent_or_guardian_mobile_number)s,
                %(address_line)s,
                %(city)s,
                %(district)s,
                %(pincode)s
            )
            RETURNING *;
        """

        with self.get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    sql,
                    vars={
                        "father_name": father_name,
                        "mother_name": mother_name,
                        "parent_or_guardian_mobile_number": parent_or_guardian_mobile_number,
                        "address_line": address_line,
                        "city": city,
                        "district": district,
                        "pincode": pincode
                    }
                )

                student_parental_details = cur.fetchone()

                return dict(student_parental_details)
            
    def list_student_parental_details(self):
        sql = """
            SELECT * FROM student_parental_details
        """

        with self.get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(sql)

                return cur.fetchall()
            
    def get_student_parental_details(
            self,
            student_id: int
    ):
        sql = """
            SELECT * FROM student_parental_details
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

                student_parental_details_by_id = cur.fetchone()

                return dict(student_parental_details_by_id)
            
    def update_student_parental_details(
            self,
            student_id: int,
            father_name: str,
            mother_name: str,
            parent_or_guardian_mobile_number: str,
            address_line: str,
            city: str,
            district: str,
            pincode: str
    ):
        sql = """
            UPDATE student_parental_details
            SET
                father_name = %(father_name)s,
                mother_name = %(mother_name)s,
                parent_or_guardian_mobile_number = %(parent_or_guardian_mobile_number)s,
                address_line = %(address_line)s,
                city = %(city)s,
                district = %(district)s,
                pincode = %(pincode)s
            WHERE student_id = %(student_id)s
            RETURNING *;
        """

        with self.get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    sql,
                    vars={
                        "student_id": student_id,
                        "father_name": father_name,
                        "mother_name": mother_name,
                        "parent_or_guardian_mobile_number": parent_or_guardian_mobile_number,
                        "address_line": address_line,
                        "city": city,
                        "district": district,
                        "pincode": pincode
                    }
                )

                updated_student_parental_details = cur.fetchone()

                return dict(updated_student_parental_details)
            