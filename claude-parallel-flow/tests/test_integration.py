class TestCreateProduct:
    def test_create_product(self, client, sample_product):
        res = client.post("/api/products", json=sample_product)
        assert res.status_code == 201
        data = res.json()
        assert data["name"] == sample_product["name"]
        assert data["price"] == sample_product["price"]
        assert "id" in data

    def test_create_product_invalid(self, client):
        res = client.post("/api/products", json={"name": "", "price": -1, "stock": -1})
        assert res.status_code == 422


class TestListProducts:
    def test_list_empty(self, client):
        res = client.get("/api/products")
        assert res.status_code == 200
        assert res.json() == []

    def test_list_after_create(self, client, sample_product):
        client.post("/api/products", json=sample_product)
        res = client.get("/api/products")
        assert len(res.json()) == 1


class TestGetProduct:
    def test_get_existing(self, client, sample_product):
        create_res = client.post("/api/products", json=sample_product)
        pid = create_res.json()["id"]
        res = client.get(f"/api/products/{pid}")
        assert res.status_code == 200
        assert res.json()["name"] == sample_product["name"]

    def test_get_not_found(self, client):
        res = client.get("/api/products/999")
        assert res.status_code == 404


class TestUpdateProduct:
    def test_update_product(self, client, sample_product):
        create_res = client.post("/api/products", json=sample_product)
        pid = create_res.json()["id"]
        res = client.put(f"/api/products/{pid}", json={"name": "Updated"})
        assert res.status_code == 200
        assert res.json()["name"] == "Updated"
        assert res.json()["price"] == sample_product["price"]

    def test_update_not_found(self, client):
        res = client.put("/api/products/999", json={"name": "X"})
        assert res.status_code == 404


class TestDeleteProduct:
    def test_delete_product(self, client, sample_product):
        create_res = client.post("/api/products", json=sample_product)
        pid = create_res.json()["id"]
        res = client.delete(f"/api/products/{pid}")
        assert res.status_code == 204
        assert client.get(f"/api/products/{pid}").status_code == 404

    def test_delete_not_found(self, client):
        res = client.delete("/api/products/999")
        assert res.status_code == 404
