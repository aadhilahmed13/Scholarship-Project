import psycopg2 as pg
from psycopg2.extras import RealDictCursor

class Userdetails:
    def __init__(self):
        self.dsn = "postgresql://avnadmin:AVNS_WQdAbZsnh1HqQ8mRw0F@scholarship-application-aadhilahmed-b957.l.aivencloud.com:23341/defaultdb"

    def get_connection(self):
        return pg.connect(
            dsn = self.dsn,
            cursor_factory = RealDictCursor
        )
    
    def create_user(
            self,
            username: str,
            email: str,
            password: str,
            role: str

    ):
        sql = """
            INSERT INTO users (username, email, password, role)
            VALUES(
                %(username)s, %(email)s, %(password)s, %(role)s
            )
            RETURNING *;
        """

        with self.get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    sql,
                    vars={
                        "username": username,
                        "email": email,
                        "password": password,
                        "role": role
                    }
                )

                new_user = cur.fetchone()

                return dict(new_user)
            
    def delete_user(
            self,
            id: int
    ):
        sql = """
            DELETE FROM users
            WHERE id = %(id)s
            RETURNING *;
        """

        with self.get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    sql,
                    vars={
                        "id": id
                    }
                )

                deleted_user = cur.fetchone()

                return dict(deleted_user)
            
    def list_users(self):
        sql ="""
            SELECT * FROM users
        """

        with self.get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(sql)

                return cur.fetchall()          

    def get_user(
            self,
            id: int
    ):
        sql = """
            SELECT * FROM users
            WHERE id = %(id)s
        """

        with self.get_connection() as conn:
            with conn.cursor() as cur:
        
                cur.execute(
                    sql,
                    vars={
                        "id": id
                    }
                )

                user_data = cur.fetchone()

                return dict(user_data)
            
    def update_user(
            self,
            id: int,
            username: str,
            email: str,
            password: str
    ):
        sql = """
            UPDATE users
            SET
                username = %(username)s,
                email = %(email)s,
                password = %(password)s
            WHERE id = %(id)s
            RETURNING *;   
        """

        with self.get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    sql,
                    vars={
                        "id": id,
                        "username": username,
                        "email": email,
                        "password": password
                    }
                )

                updated_user = cur.fetchone()

                return dict(updated_user)
            

u = Userdetails()
#new_user = u.create_user("Siva", "siva@gmail.com", "1234567890", "Student")

#print(new_user)

# updated_user = u.update_user(9,"Raj", "raj@gmail.com", "5469873210")
# print(updated_user)

# deleted_user = u.delete_user(9)
# print(deleted_user)

# user_data = u.get_user(5)
# print(user_data)

users_data = u.list_users()

for row in users_data:
    print(row)