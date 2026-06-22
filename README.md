Приложение ведет складской учёт: добавляет товары, категории, поставщиков, складские операции и смотреть отчёты по остаткам

Создать базу данных: docker run --name inventory_manager_cli -e POSTGRES_PASSWORD=inventory_pwd -e POSTGRES_DB=inventory_manager_db -e POSTGRES_USER=inventory_user -p 5435:5432 -v inventory_manager_data:/var/lib/postgresql/data -d postgres:16

