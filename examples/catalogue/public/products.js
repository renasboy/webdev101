const list = document.querySelector('#products');
const message = document.querySelector('#status');
const button = document.querySelector('#load');

async function loadProducts() {
    button.disabled = true;
    message.textContent = 'Loading…';
    list.replaceChildren();
    try {
        const response = await fetch('products.json', { cache: 'no-store' });
        if (!response.ok) throw new Error(response.status);
        const products = await response.json();
        for (const product of products) {
            const item = document.createElement('li');
            item.textContent = product.name + ' (' + product.quantity + ')';
            list.append(item);
        }
        message.textContent = 'Products: ' + products.length;
    } catch (error) {
        message.textContent = 'Could not load products. Check products.json.';
        console.error(error);
    } finally {
        button.disabled = false;
    }
}

button.addEventListener('click', loadProducts);
