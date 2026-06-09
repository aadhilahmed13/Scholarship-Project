import psycopg2 as pg
from psycopg2.extras import RealDictCursor
from dotenv import load_dotenv
import os
from pydantic import BaseModel

load_dotenv()

class User(BaseModel):
    username: str
    email: str
    password: str
    role: str

class UserDetails:
    def __init__(self):
        self.dsn = os.getenv("DATABASE_URL")
    
    def get_connection(self):
        return pg.connect(
            dsn = self.dsn,
            cursor_factory = RealDictCursor
        )
    
    def create_user(
            self,
            user: User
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
                    user.model_dump()
                )

                new_user = cur.fetchone()

                return User.model_validate(new_user)
            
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
                    {"id": id}
                )

                deleted_user = cur.fetchone()

                return User.model_validate(deleted_user)
            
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
                    {"id": id}
                )

                user_data = cur.fetchone()

                return User.model_validate(user_data)
            
    def update_username(
            self,
            id: int,
            username: str
    ):
        sql = """
            UPDATE users
            SET
                username = %(username)s
            WHERE id = %(id)s
            RETURNING *;   
        """

        with self.get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    sql,
                    {
                        "id": id,
                        "username": username
                    }
                    
                )

                updated_username = cur.fetchone()

                return User.model_validate(updated_username)
            
    def update_password(
            self,
            id: int,
            password: str
    ):
        sql = """
            UPDATE users
            SET
                password = %(password)s
            WHERE id = %(id)s
            RETURNING *;
        """

        with self.get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute(
                    sql,
                    {
                        "id": id,
                        "password": password
                    }                    
                )

                updated_password = cur.fetchone()

                return User.model_validate(updated_password)
            
            

# u = UserDetails()
#new_user = u.create_user("Siva", "siva@gmail.com", "1234567890", "Student")

#print(new_user)

# updated_user = u.update_user(9,"Raj", "raj@gmail.com", "5469873210")
# print(updated_user)

# deleted_user = u.delete_user(9)
# print(deleted_user)

# user_data = u.get_user(5)
# print(user_data)

# users_data = u.list_users()

# for row in users_data:
#     print(row)
